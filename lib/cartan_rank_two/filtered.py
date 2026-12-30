"""Exact ``GF(2)`` tools for small filtered bipartite presentations.

The quotient-dual flags in :mod:`lib.cartan_rank_two.flags` describe the
associated graded algebra.  This module supplies the reusable next layer:
higher tails on minimal relations, the cubic-arrow gauge, exact truncated
two-sided ideals, and relation-socle recurrence tests used throughout the
rank-two Cartan campaign.

Paths and tensor factors use the same left-to-right, left-major conventions
as :func:`bipartite_words` and :func:`gf2_tensor`.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Callable, Iterable, Literal, Sequence

from .flags import (
    BipartiteArrowCounts,
    BipartiteDualLayer,
    bipartite_words,
    gf2_primal_representatives_dual_to,
)
from .gf2 import (
    GF2Basis,
    GF2LinearMapKernelCache,
    GF2QuotientSyndromeBatch,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_dot_product_syndromes,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_intersection_basis,
    gf2_linear_map_kernel,
    gf2_nullspace,
    gf2_span,
    gf2_tensor_subspace,
)


@dataclass(frozen=True)
class GF2BipartiteTailSlot:
    """One coordinate of a higher tail on a minimal relation."""

    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


@dataclass(frozen=True)
class GF2QuadraticTopSocleCertificate:
    """Exact pure-quadratic recurrence test for a filtered presentation."""

    actual_quadratic_relations: tuple[GF2Basis, GF2Basis]
    test_spaces: tuple[GF2Basis, GF2Basis, GF2Basis, GF2Basis]

    @property
    def test_dimensions(self) -> tuple[int, int, int, int]:
        return tuple(len(space) for space in self.test_spaces)

    @property
    def has_recurrence(self) -> bool:
        return any(self.test_spaces)

    def to_dict(self) -> dict[str, object]:
        return {
            "actual_quadratic_relations": [
                list(space) for space in self.actual_quadratic_relations
            ],
            "test_spaces": [list(space) for space in self.test_spaces],
            "test_dimensions": list(self.test_dimensions),
            "side_mask": sum(
                bool(space) << index for index, space in enumerate(self.test_spaces)
            ),
            "has_recurrence": self.has_recurrence,
        }


@dataclass(frozen=True)
class GF2RelationSocleRecurrenceBlock:
    """One exact recurrence block in the prescribed cutoff quotient."""

    module_side: str
    relation_start: int
    relation_end: int
    recurrence_rank: int
    rank_scope: str
    witness_components: tuple[
        tuple[tuple[int, int, int], ...],
        ...,
    ]
    witness_tail_components: tuple[
        tuple[tuple[int, int, int, int], ...],
        ...,
    ] = ()

    @property
    def syzygy_simple(self) -> int:
        return (
            self.relation_start
            if self.module_side == "right"
            else self.relation_end
        )

    @property
    def summand_simple(self) -> int:
        return (
            self.relation_end
            if self.module_side == "right"
            else self.relation_start
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "relation_start": self.relation_start,
            "relation_end": self.relation_end,
            "syzygy_simple": self.syzygy_simple,
            "summand_simple": self.summand_simple,
            "recurrence_rank": self.recurrence_rank,
            "rank_scope": self.rank_scope,
            "witness_components": [
                [list(component) for component in witness]
                for witness in self.witness_components
            ],
            "witness_tail_components": [
                [
                    {
                        "tail_coordinate": slot_index,
                        "component": [start, degree, bits],
                    }
                    for slot_index, start, degree, bits in witness
                ]
                for witness in self.witness_tail_components
            ],
        }


@dataclass(frozen=True)
class GF2RelationSocleRecurrenceCertificate:
    """Exact simple summands forced by minimal relations at a cutoff."""

    loewy_length: int
    blocks: tuple[GF2RelationSocleRecurrenceBlock, ...]
    search_scope: str

    @property
    def self_recurrence(self) -> bool:
        return any(
            block.syzygy_simple == block.summand_simple
            for block in self.blocks
        )

    def side_cycle(self, module_side: str) -> bool:
        if module_side not in {"right", "left"}:
            raise ValueError("module_side must be 'right' or 'left'")
        edges = {
            (block.syzygy_simple, block.summand_simple)
            for block in self.blocks
            if block.module_side == module_side
        }
        return (0, 1) in edges and (1, 0) in edges

    @property
    def right_cycle(self) -> bool:
        return self.side_cycle("right")

    @property
    def left_cycle(self) -> bool:
        return self.side_cycle("left")

    @property
    def has_recurrence_cycle(self) -> bool:
        return self.self_recurrence or self.right_cycle or self.left_cycle

    @property
    def has_forced_simple_summand(self) -> bool:
        """Whether some second syzygy has a forced simple summand."""

        return bool(self.blocks)

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether finite global dimension is excluded at this cutoff."""

        return self.has_forced_simple_summand

    def to_dict(self) -> dict[str, object]:
        return {
            "loewy_length": self.loewy_length,
            "search_scope": self.search_scope,
            "cycle_detection_complete": True,
            "cutoff_assumption": (
                f"arrow_ideal^{self.loewy_length} is contained in the "
                "defining ideal"
            ),
            "blocks": [block.to_dict() for block in self.blocks],
            "self_recurrence": self.self_recurrence,
            "right_cycle": self.right_cycle,
            "left_cycle": self.left_cycle,
            "has_recurrence_cycle": self.has_recurrence_cycle,
            "has_forced_simple_summand": self.has_forced_simple_summand,
            "prescribed_profile_decision": (
                "profile-mismatch-or-infinite-global-dimension"
                if self.closes_prescribed_profile
                else "not-closed"
            ),
        }


def _dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def gf2_substitute_bipartite_arrow(
    relation: int,
    *,
    arrow_counts: BipartiteArrowCounts,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    """Return the first-order change from one arrow-to-path substitution."""

    if lift_degree < 1 or lift_degree % 2 != 1:
        raise ValueError("a bipartite arrow lift must have positive odd degree")
    if arrow_start not in (0, 1):
        raise ValueError("the arrow starting vertex must be zero or one")
    if not 0 <= arrow_index < arrow_counts[arrow_start]:
        raise ValueError("the arrow index is outside its starting vertex")
    old_words = bipartite_words(
        arrow_counts,
        relation_start,
        relation_degree,
    )
    lift_words = bipartite_words(arrow_counts, arrow_start, lift_degree)
    if relation < 0 or relation >= 1 << len(old_words):
        raise ValueError("the relation lies outside its path space")
    if lift < 0 or lift >= 1 << len(lift_words):
        raise ValueError("the lift lies outside its path space")
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(
        arrow_counts,
        relation_start,
        target_degree,
    )
    target_index = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = word[:position] + lift_word + word[position + 1 :]
                        answer ^= 1 << target_index[changed]
            vertex = 1 - vertex
    return answer


def gf2_bipartite_tail_slots(
    signature: Sequence[BipartiteDualLayer],
    minimal_relations: Sequence[BipartiteDualLayer],
    arrow_counts: BipartiteArrowCounts,
    *,
    relation_degrees: Iterable[int] = (2, 3),
    degree_jump: int = 2,
) -> tuple[GF2BipartiteTailSlot, ...]:
    """Choose coordinates for higher tails modulo the graded ideal.

    A relation of degree ``d`` may acquire a tail in degree
    ``d + degree_jump``.  The returned representatives are Kronecker-dual to
    the recorded quotient-dual layer, so a tail is encoded by one bit per
    returned slot.
    """

    if degree_jump != 2:
        raise ValueError("filtered tail slots currently support degree jump two")
    slots = []
    for degree in tuple(relation_degrees):
        if degree < 2 or degree > len(minimal_relations):
            raise ValueError("a requested relation degree is unavailable")
        target_degree = degree + degree_jump
        if target_degree > len(signature):
            continue
        for start in (0, 1):
            dual = signature[target_degree - 1][start]
            primal = gf2_primal_representatives_dual_to(
                dual,
                len(bipartite_words(arrow_counts, start, target_degree)),
            )
            for relation_index, relation in enumerate(
                minimal_relations[degree - 1][start]
            ):
                for target_index, representative in enumerate(primal):
                    slots.append(
                        GF2BipartiteTailSlot(
                            degree=degree,
                            start=start,
                            relation_index=relation_index,
                            relation=relation,
                            target_degree=target_degree,
                            target_index=target_index,
                            target_representative=representative,
                        )
                    )
    return tuple(slots)


def gf2_bipartite_arrow_lift_gauge_basis(
    signature: Sequence[BipartiteDualLayer],
    arrow_counts: BipartiteArrowCounts,
    slots: Sequence[GF2BipartiteTailSlot],
    *,
    lift_degree: int = 3,
) -> GF2Basis:
    """Return the tail-coordinate image of all arrow-to-path lifts."""

    if lift_degree != 3:
        raise ValueError("the maintained arrow gauge uses cubic lifts")
    if lift_degree > len(signature):
        raise ValueError("the requested lift layer is unavailable")
    if any(slot.target_degree != slot.degree + 2 for slot in slots):
        raise ValueError("a tail slot is incompatible with the cubic-arrow gauge")
    columns = []
    for arrow_start in (0, 1):
        quotient_lifts = gf2_primal_representatives_dual_to(
            signature[lift_degree - 1][arrow_start],
            len(bipartite_words(arrow_counts, arrow_start, lift_degree)),
        )
        for arrow_index in range(arrow_counts[arrow_start]):
            for lift in quotient_lifts:
                column = 0
                for slot_index, slot in enumerate(slots):
                    variation = gf2_substitute_bipartite_arrow(
                        slot.relation,
                        arrow_counts=arrow_counts,
                        relation_start=slot.start,
                        relation_degree=slot.degree,
                        arrow_start=arrow_start,
                        arrow_index=arrow_index,
                        lift=lift,
                        lift_degree=lift_degree,
                    )
                    dual = signature[slot.target_degree - 1][slot.start]
                    if _dot(dual[slot.target_index], variation):
                        column |= 1 << slot_index
                columns.append(column)
    return gf2_canonical_basis(columns)


def gf2_filtered_tail_targets(
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
) -> dict[tuple[int, int, int], int]:
    """Decode a tail bit vector into one target per minimal relation."""

    if tail_bits < 0 or tail_bits >= 1 << len(slots):
        raise ValueError("the tail vector lies outside its coordinate space")
    targets: dict[tuple[int, int, int], int] = {}
    for slot_index, slot in enumerate(slots):
        if tail_bits >> slot_index & 1:
            key = (slot.degree, slot.start, slot.relation_index)
            targets[key] = targets.get(key, 0) ^ slot.target_representative
    return targets


def gf2_actual_relation_kernel(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
    *,
    degree: int,
    start: int,
) -> GF2Basis:
    """Return combinations whose higher tails cancel exactly."""

    relations = minimal_relations[degree - 1][start]
    columns = [0] * len(relations)
    for slot_index, slot in enumerate(slots):
        if slot.degree != degree or slot.start != start:
            continue
        if tail_bits >> slot_index & 1:
            columns[slot.relation_index] ^= 1 << slot.target_index
    actual = []
    for coefficients in range(1 << len(relations)):
        target = 0
        relation = 0
        for index, leading in enumerate(relations):
            if coefficients >> index & 1:
                target ^= columns[index]
                relation ^= leading
        if target == 0:
            actual.append(relation)
    return gf2_canonical_basis(actual)


def gf2_quadratic_top_test_dimensions(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
    arrow_counts: BipartiteArrowCounts,
) -> tuple[int, int, int, int]:
    """Return dimensions of the four exact same-simple top-socle tests."""

    forward, backward = arrow_counts
    r0 = gf2_actual_relation_kernel(
        minimal_relations,
        slots,
        tail_bits,
        degree=2,
        start=0,
    )
    r1 = gf2_actual_relation_kernel(
        minimal_relations,
        slots,
        tail_bits,
        degree=2,
        start=1,
    )
    left0 = gf2_full_left_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    right0 = gf2_full_right_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    left1 = gf2_full_left_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    right1 = gf2_full_right_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                tuple(1 << index for index in range(forward)),
                left1,
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                tuple(1 << index for index in range(backward)),
                left0,
                forward,
            ),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                right1,
                tuple(1 << index for index in range(backward)),
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                right0,
                tuple(1 << index for index in range(forward)),
                forward,
            ),
        ),
    )
    return tuple(len(test) for test in tests)


def _checked_component_relations(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
) -> tuple[tuple[tuple[int, int, int], ...], ...]:
    """Validate and normalize serialized bipartite relation components."""

    counts = tuple(arrow_counts)
    if len(counts) != 2 or any(
        not isinstance(count, int) or isinstance(count, bool) or count <= 0
        for count in counts
    ):
        raise ValueError("arrow_counts must contain two positive integers")

    checked: list[tuple[tuple[int, int, int], ...]] = []
    for relation in relations:
        components = tuple(
            tuple(component) for component in relation
        )
        if not components:
            raise ValueError("a defining relation cannot be zero")
        if any(len(component) != 3 for component in components):
            raise ValueError("relation components must be [start, degree, bits]")
        degrees = tuple(component[1] for component in components)
        if degrees != tuple(sorted(set(degrees))):
            raise ValueError("relation component degrees must strictly increase")
        endpoint = None
        for component in components:
            start, degree, bits = component
            if (
                not isinstance(start, int)
                or isinstance(start, bool)
                or start not in (0, 1)
                or not isinstance(degree, int)
                or isinstance(degree, bool)
                or degree < 2
                or not isinstance(bits, int)
                or isinstance(bits, bool)
                or bits <= 0
                or bits >= 1 << len(bipartite_words(counts, start, degree))
            ):
                raise ValueError("a relation component is invalid")
            component_endpoint = (start, (start + degree) % 2)
            if endpoint is None:
                endpoint = component_endpoint
            elif endpoint != component_endpoint:
                raise ValueError("relation components have different endpoints")
        checked.append(
            tuple(
                (int(start), int(degree), int(bits))
                for start, degree, bits in components
            )
        )
    return tuple(checked)


def _component_actual_quadratic_relations(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
) -> tuple[GF2Basis, GF2Basis]:
    """Recover ``I intersect kQ_2`` from a minimal filtered relation basis."""

    counts = tuple(arrow_counts)
    checked = _checked_component_relations(relations, counts)

    answer = []
    for start in (0, 1):
        quadratic = tuple(
            components
            for components in checked
            if components[0][0] == start and components[0][1] == 2
        )
        coordinates = sorted(
            {
                (degree, path_index)
                for components in quadratic
                for _component_start, degree, bits in components[1:]
                for path_index in range(bits.bit_length())
                if bits >> path_index & 1
            }
        )
        coordinate_index = {
            coordinate: index for index, coordinate in enumerate(coordinates)
        }
        tail_columns = []
        leading_columns = []
        for components in quadratic:
            leading_columns.append(components[0][2])
            column = 0
            for _component_start, degree, bits in components[1:]:
                for path_index in range(bits.bit_length()):
                    if bits >> path_index & 1:
                        column |= 1 << coordinate_index[degree, path_index]
            tail_columns.append(column)
        equations = tuple(
            sum(
                ((column >> coordinate) & 1) << relation_index
                for relation_index, column in enumerate(tail_columns)
            )
            for coordinate in range(len(coordinates))
        )
        kernel = gf2_nullspace(equations, len(quadratic))
        answer.append(
            gf2_canonical_basis(
                gf2_apply_linear_map(leading_columns, coefficients)
                for coefficients in kernel
            )
        )
    return (answer[0], answer[1])


def gf2_component_quadratic_top_socle_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
) -> GF2QuadraticTopSocleCertificate:
    """Test the four exact right/left quadratic top-socle recurrences."""

    counts = tuple(arrow_counts)
    r0, r1 = _component_actual_quadratic_relations(
        relations,
        counts,
    )
    forward, backward = counts
    left0 = gf2_full_left_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    right0 = gf2_full_right_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    left1 = gf2_full_left_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    right1 = gf2_full_right_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    forward_standard = tuple(1 << index for index in range(forward))
    backward_standard = tuple(1 << index for index in range(backward))
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                forward_standard,
                left1,
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                backward_standard,
                left0,
                forward,
            ),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                right1,
                backward_standard,
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                right0,
                forward_standard,
                forward,
            ),
        ),
    )
    return GF2QuadraticTopSocleCertificate(
        actual_quadratic_relations=(r0, r1),
        test_spaces=tests,
    )


@lru_cache(maxsize=None)
def _block_offsets(
    arrow_counts: BipartiteArrowCounts,
    max_degree: int,
) -> tuple[dict[tuple[int, int], tuple[int, int]], int]:
    if max_degree < 2:
        raise ValueError("the truncation degree must be at least two")
    offsets = {}
    cursor = 0
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            width = len(bipartite_words(arrow_counts, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets, cursor


def _embed(
    arrow_counts: BipartiteArrowCounts,
    max_degree: int,
    degree: int,
    start: int,
    bits: int,
) -> int:
    offset, width = _block_offsets(arrow_counts, max_degree)[0][(degree, start)]
    if bits < 0 or bits >= 1 << width:
        raise ValueError("a path vector lies outside its truncated block")
    return bits << offset


def _project(
    arrow_counts: BipartiteArrowCounts,
    max_degree: int,
    polynomial: int,
    degree: int,
    start: int,
) -> int:
    offset, width = _block_offsets(arrow_counts, max_degree)[0][(degree, start)]
    return (polynomial >> offset) & ((1 << width) - 1)


def _multiply_block(
    bits: int,
    *,
    arrow_counts: BipartiteArrowCounts,
    start: int,
    degree: int,
    left_word: tuple[int, ...],
    right_word: tuple[int, ...],
) -> tuple[int, int, int]:
    old_words = bipartite_words(arrow_counts, start, degree)
    new_start = (start - len(left_word)) % 2
    new_degree = degree + len(left_word) + len(right_word)
    new_words = bipartite_words(arrow_counts, new_start, new_degree)
    indices = {word: index for index, word in enumerate(new_words)}
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << indices[left_word + word + right_word]
    return new_start, new_degree, answer


@lru_cache(maxsize=None)
def _multiplier_words(
    arrow_counts: BipartiteArrowCounts,
    relation_start: int,
    relation_degree: int,
    max_degree: int,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    relation_end = (relation_start + relation_degree) % 2
    answer = []
    for added in range(max_degree - relation_degree + 1):
        for left_degree in range(added + 1):
            right_degree = added - left_degree
            left_start = (relation_start - left_degree) % 2
            for left_word in bipartite_words(
                arrow_counts,
                left_start,
                left_degree,
            ):
                for right_word in bipartite_words(
                    arrow_counts,
                    relation_end,
                    right_degree,
                ):
                    answer.append((left_word, right_word))
    return tuple(answer)


def gf2_filtered_ideal_basis(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> GF2Basis:
    """Return the two-sided ideal through ``max_degree`` exactly."""

    if any(slot.target_degree != slot.degree + 2 for slot in slots):
        raise ValueError("filtered ideals currently support degree jump two")
    targets = gf2_filtered_tail_targets(slots, tail_bits)
    rows = []
    upper_degree = min(max_degree, len(minimal_relations))
    for degree in range(2, upper_degree + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal_relations[degree - 1][start]
            ):
                polynomial = _embed(
                    arrow_counts,
                    max_degree,
                    degree,
                    start,
                    leading,
                )
                target = targets.get((degree, start, relation_index), 0)
                target_degree = degree + 2
                if target and target_degree <= max_degree:
                    polynomial ^= _embed(
                        arrow_counts,
                        max_degree,
                        target_degree,
                        start,
                        target,
                    )
                for left_word, right_word in _multiplier_words(
                    arrow_counts,
                    start,
                    degree,
                    max_degree,
                ):
                    product = 0
                    for current_degree in range(
                        degree,
                        max_degree + 1,
                        2,
                    ):
                        bits = _project(
                            arrow_counts,
                            max_degree,
                            polynomial,
                            current_degree,
                            start,
                        )
                        if not bits:
                            continue
                        new_degree = current_degree + len(left_word) + len(right_word)
                        if new_degree > max_degree:
                            continue
                        new_start, _, block = _multiply_block(
                            bits,
                            arrow_counts=arrow_counts,
                            start=start,
                            degree=current_degree,
                            left_word=left_word,
                            right_word=right_word,
                        )
                        product ^= _embed(
                            arrow_counts,
                            max_degree,
                            new_degree,
                            new_start,
                            block,
                        )
                    if product:
                        rows.append(product)
    return gf2_canonical_basis(rows)


def gf2_filtered_quotient_dimension(
    ideal_basis: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> int:
    """Return the quotient dimension after imposing ``J^(max_degree+1)=0``."""

    ambient_dimension = _block_offsets(arrow_counts, max_degree)[1]
    return (
        2
        + sum(arrow_counts)
        + ambient_dimension
        - len(gf2_canonical_basis(ideal_basis))
    )


def gf2_component_truncated_ideal_basis(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> GF2Basis:
    """Return the generated ideal through ``max_degree`` exactly."""

    counts = tuple(arrow_counts)
    checked = _checked_component_relations(relations, counts)
    if max_degree < 2:
        raise ValueError("max_degree must be at least two")
    rows = []
    for components in checked:
        relation_start = components[0][0]
        leading_degree = components[0][1]
        if leading_degree > max_degree:
            continue
        for left_word, right_word in _multiplier_words(
            counts,
            relation_start,
            leading_degree,
            max_degree,
        ):
            product = 0
            for component_start, degree, bits in components:
                target_degree = degree + len(left_word) + len(right_word)
                if target_degree > max_degree:
                    continue
                target_start, checked_degree, block = _multiply_block(
                    bits,
                    arrow_counts=counts,
                    start=component_start,
                    degree=degree,
                    left_word=left_word,
                    right_word=right_word,
                )
                if checked_degree != target_degree:
                    raise RuntimeError("relation-product degree changed")
                product ^= _embed(
                    counts,
                    max_degree,
                    target_degree,
                    target_start,
                    block,
                )
            if product:
                rows.append(product)
    return gf2_canonical_basis(rows)


def _arrow_ideal_multiple_basis(
    ideal_basis: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> GF2Basis:
    """Return ``RI+IR`` through degree ``max_degree+1``."""

    counts = tuple(arrow_counts)
    ambient = _block_offsets(counts, max_degree)[1]
    basis = gf2_canonical_basis(ideal_basis)
    if any(row >= 1 << ambient for row in basis):
        raise ValueError("the truncated ideal basis has the wrong ambient space")
    target_degree_bound = max_degree + 1
    rows = []
    for polynomial in basis:
        blocks = []
        endpoints = set()
        for degree in range(2, max_degree + 1):
            for start in (0, 1):
                bits = _project(
                    counts,
                    max_degree,
                    polynomial,
                    degree,
                    start,
                )
                if bits:
                    blocks.append((degree, start, bits))
                    endpoints.add((start, (start + degree) % 2))
        if len(endpoints) != 1:
            raise ValueError(
                "a truncated ideal basis row mixes endpoint blocks"
            )
        relation_start, relation_end = next(iter(endpoints))
        for side, arrow_count in (
            ("left", counts[1 - relation_start]),
            ("right", counts[relation_end]),
        ):
            for arrow_index in range(arrow_count):
                product = 0
                for degree, start, bits in blocks:
                    left_word = (arrow_index,) if side == "left" else ()
                    right_word = (arrow_index,) if side == "right" else ()
                    target_start, target_degree, block = _multiply_block(
                        bits,
                        arrow_counts=counts,
                        start=start,
                        degree=degree,
                        left_word=left_word,
                        right_word=right_word,
                    )
                    product ^= _embed(
                        counts,
                        target_degree_bound,
                        target_degree,
                        target_start,
                        block,
                    )
                if product:
                    rows.append(product)
    return gf2_canonical_basis(rows)


def _orthogonal_syndrome(
    polynomial: int,
    annihilator: Sequence[int],
) -> int:
    if not polynomial:
        return 0
    return sum(
        ((polynomial & dual).bit_count() & 1) << index
        for index, dual in enumerate(annihilator)
    )


def _orthogonal_syndrome_batch(
    polynomials: Iterable[int],
    annihilator: Sequence[int],
) -> dict[int, int]:
    """Evaluate one annihilator on many sparse polynomials by transposition."""

    return gf2_dot_product_syndromes(
        polynomials,
        annihilator,
    )


def _quotient_remainder(polynomial: int, basis: Sequence[int]) -> int:
    """Return the canonical remainder modulo a reduced binary basis."""

    remainder = polynomial
    for row in basis:
        if remainder >> (row.bit_length() - 1) & 1:
            remainder ^= row
    return remainder


@lru_cache(maxsize=4_096)
def _relation_annihilation_channel_polynomials(
    components: tuple[tuple[int, int, int], ...],
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
    module_side: str,
) -> tuple[int, ...]:
    """Return the ordered arrow-product channels of one relation lift."""

    counts = arrow_counts
    relation_start = components[0][0]
    relation_end = (relation_start + components[0][1]) % 2
    channels: dict[tuple[int, int], int] = {}
    for component_start, degree, bits in components:
        if degree > max_degree:
            continue
        for path_index, word in enumerate(
            bipartite_words(counts, component_start, degree)
        ):
            if not bits >> path_index & 1:
                continue
            if module_side == "right":
                factor_arrow = word[0]
                outside_count = counts[relation_end]
                new_start = 1 - relation_start
                for outside_arrow in range(outside_count):
                    new_word = word[1:] + (outside_arrow,)
                    block_index = bipartite_words(
                        counts,
                        new_start,
                        degree,
                    ).index(new_word)
                    channel = (factor_arrow, outside_arrow)
                    channels[channel] = channels.get(channel, 0) ^ _embed(
                        counts,
                        max_degree,
                        degree,
                        new_start,
                        1 << block_index,
                    )
            elif module_side == "left":
                factor_arrow = word[-1]
                outside_count = counts[1 - relation_start]
                new_start = 1 - relation_start
                for outside_arrow in range(outside_count):
                    new_word = (outside_arrow,) + word[:-1]
                    block_index = bipartite_words(
                        counts,
                        new_start,
                        degree,
                    ).index(new_word)
                    channel = (factor_arrow, outside_arrow)
                    channels[channel] = channels.get(channel, 0) ^ _embed(
                        counts,
                        max_degree,
                        degree,
                        new_start,
                        1 << block_index,
                    )
            else:
                raise ValueError("module_side must be 'right' or 'left'")

    if module_side == "right":
        ordered_channels = (
            (factor_arrow, outside_arrow)
            for factor_arrow in range(counts[relation_start])
            for outside_arrow in range(counts[relation_end])
        )
    else:
        ordered_channels = (
            (factor_arrow, outside_arrow)
            for factor_arrow in range(counts[1 - relation_end])
            for outside_arrow in range(counts[1 - relation_start])
        )
    return tuple(channels.get(channel, 0) for channel in ordered_channels)


def _relation_annihilation_column(
    components: Sequence[tuple[int, int, int]],
    *,
    arrow_counts: BipartiteArrowCounts,
    ideal_annihilator: Sequence[int] | None,
    syndrome_dimension: int,
    max_degree: int,
    module_side: str,
    syndrome_cache: dict[int, int] | None = None,
) -> int:
    """Encode all arrow products of one fixed relation-vector lift."""

    if (
        not isinstance(syndrome_dimension, int)
        or isinstance(syndrome_dimension, bool)
        or syndrome_dimension < 0
    ):
        raise ValueError("syndrome_dimension must be nonnegative")
    if (
        ideal_annihilator is not None
        and syndrome_dimension != len(ideal_annihilator)
    ):
        raise ValueError(
            "syndrome_dimension does not match the annihilator"
        )
    counts = tuple(arrow_counts)
    channel_polynomials = _relation_annihilation_channel_polynomials(
        tuple(components),
        arrow_counts=counts,
        max_degree=max_degree,
        module_side=module_side,
    )
    if syndrome_cache is None:
        syndrome_cache = {}
    column = 0
    coordinate = 0
    for polynomial in channel_polynomials:
        syndrome = syndrome_cache.get(polynomial)
        if syndrome is None:
            if ideal_annihilator is None:
                raise RuntimeError(
                    "a precomputed quotient syndrome is missing"
                )
            syndrome = _orthogonal_syndrome(
                polynomial,
                ideal_annihilator,
            )
            syndrome_cache[polynomial] = syndrome
        column |= syndrome << coordinate
        coordinate += syndrome_dimension
    return column


def _polynomial_components(
    polynomial: int,
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
    start: int,
    end: int,
) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (start, degree, bits)
        for degree in range(2, max_degree + 1)
        if (start + degree) % 2 == end
        and (
            bits := _project(
                arrow_counts,
                max_degree,
                polynomial,
                degree,
                start,
            )
        )
    )


def _ideal_basis_by_endpoint(
    ideal_basis: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> dict[tuple[int, int], GF2Basis]:
    rows: dict[tuple[int, int], list[int]] = {}
    for polynomial in ideal_basis:
        endpoints = {
            (start, (start + degree) % 2)
            for degree in range(2, max_degree + 1)
            for start in (0, 1)
            if _project(
                arrow_counts,
                max_degree,
                polynomial,
                degree,
                start,
            )
        }
        if len(endpoints) != 1:
            raise ValueError(
                "a truncated ideal basis row mixes endpoint blocks"
            )
        rows.setdefault(next(iter(endpoints)), []).append(polynomial)
    return {
        endpoint: gf2_canonical_basis(values)
        for endpoint, values in rows.items()
    }


def _component_polynomial(
    components: Sequence[tuple[int, int, int]],
    arrow_counts: BipartiteArrowCounts,
    *,
    max_degree: int,
) -> int:
    polynomial = 0
    for start, degree, bits in components:
        if degree <= max_degree:
            polynomial ^= _embed(
                arrow_counts,
                max_degree,
                degree,
                start,
                bits,
            )
    return polynomial


def _relation_socle_block_from_columns(
    *,
    module_side: str,
    start: int,
    end: int,
    source_polynomials: Sequence[int],
    annihilation_columns: Sequence[int],
    radical_multiple_basis: GF2Basis,
    arrow_counts: BipartiteArrowCounts,
    loewy_length: int,
    rank_scope: str,
) -> GF2RelationSocleRecurrenceBlock | None:
    if len(source_polynomials) != len(annihilation_columns):
        raise ValueError("relation sources and annihilation columns differ")
    if not source_polynomials:
        return None
    annihilation_kernel = gf2_linear_map_kernel(
        annihilation_columns
    )
    image_basis: GF2Basis = ()
    witnesses = []
    for coefficients in annihilation_kernel:
        polynomial = gf2_apply_linear_map(
            source_polynomials,
            coefficients,
        )
        image = _quotient_remainder(
            polynomial,
            radical_multiple_basis,
        )
        enlarged = gf2_canonical_basis((*image_basis, image))
        if len(enlarged) == len(image_basis):
            continue
        image_basis = enlarged
        witnesses.append(
            _polynomial_components(
                polynomial,
                arrow_counts,
                max_degree=loewy_length,
                start=start,
                end=end,
            )
        )
    if not witnesses:
        return None
    return GF2RelationSocleRecurrenceBlock(
        module_side=module_side,
        relation_start=start,
        relation_end=end,
        recurrence_rank=len(image_basis),
        rank_scope=rank_scope,
        witness_components=tuple(witnesses),
    )


def _minimal_relation_section_block_from_columns(
    *,
    module_side: str,
    start: int,
    end: int,
    source_polynomials: Sequence[int],
    annihilation_columns: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    loewy_length: int,
    kernel_cache: GF2LinearMapKernelCache | None = None,
) -> GF2RelationSocleRecurrenceBlock | None:
    """Use source independence in ``I/(JI+IJ)`` for one section block."""

    if len(source_polynomials) != len(annihilation_columns):
        raise ValueError("relation sources and annihilation columns differ")
    if not source_polynomials:
        return None
    annihilation_kernel = (
        gf2_linear_map_kernel(annihilation_columns)
        if kernel_cache is None
        else kernel_cache(annihilation_columns)
    )
    if not annihilation_kernel:
        return None
    witnesses = tuple(
        _polynomial_components(
            gf2_apply_linear_map(
                source_polynomials,
                coefficients,
            ),
            arrow_counts,
            max_degree=loewy_length,
            start=start,
            end=end,
        )
        for coefficients in annihilation_kernel
    )
    return GF2RelationSocleRecurrenceBlock(
        module_side=module_side,
        relation_start=start,
        relation_end=end,
        recurrence_rank=len(annihilation_kernel),
        rank_scope="defining-relation-section",
        witness_components=witnesses,
    )


def _relation_socle_block(
    *,
    module_side: str,
    start: int,
    end: int,
    low_source_basis: GF2Basis,
    cutoff_source_basis: GF2Basis,
    arrow_counts: BipartiteArrowCounts,
    ideal_annihilator: GF2Basis,
    radical_multiple_basis: GF2Basis,
    max_degree: int,
    loewy_length: int,
    syndrome_cache: dict[int, int],
) -> GF2RelationSocleRecurrenceBlock | None:
    source_basis = (*low_source_basis, *cutoff_source_basis)
    annihilation_columns = tuple(
        _relation_annihilation_column(
            _polynomial_components(
                polynomial,
                arrow_counts,
                max_degree=max_degree,
                start=start,
                end=end,
            ),
            arrow_counts=arrow_counts,
            ideal_annihilator=ideal_annihilator,
            syndrome_dimension=len(ideal_annihilator),
            max_degree=max_degree,
            module_side=module_side,
            syndrome_cache=syndrome_cache,
        )
        for polynomial in low_source_basis
    ) + (0,) * len(cutoff_source_basis)
    return _relation_socle_block_from_columns(
        module_side=module_side,
        start=start,
        end=end,
        source_polynomials=source_basis,
        annihilation_columns=annihilation_columns,
        radical_multiple_basis=radical_multiple_basis,
        arrow_counts=arrow_counts,
        loewy_length=loewy_length,
        rank_scope="full-minimal-relation-space",
    )


def _gf2_component_relation_socle_recurrence_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    truncated_ideal_basis: Sequence[int] | None = None,
    truncated_ideal_annihilator: Sequence[int] | None = None,
    search_phase: Literal[
        "complete",
        "defining-relation-section",
        "full-ideal",
    ] = "complete",
    defining_relations_flat_minimal_mod_radical: bool = False,
    exact_annihilator_prevalidated: bool = False,
    exact_quotient_syndromes: Callable[
        [Sequence[int]],
        GF2QuotientSyndromeBatch,
    ]
    | None = None,
    relation_kernel_cache: GF2LinearMapKernelCache | None = None,
) -> GF2RelationSocleRecurrenceCertificate:
    """Implementation with an optional caller-certified truncated ideal.

    When supplied, the basis must be the exact ideal generated by ``relations``
    through degree ``loewy_length - 1``. Public callers normally use the
    reconstructing wrapper below.
    """

    if (
        not isinstance(loewy_length, int)
        or isinstance(loewy_length, bool)
        or loewy_length < 3
    ):
        raise ValueError("loewy_length must be an integer at least three")
    if search_phase not in {
        "complete",
        "defining-relation-section",
        "full-ideal",
    }:
        raise ValueError(
            "search_phase must be 'complete', "
            "'defining-relation-section', or 'full-ideal'"
        )
    if (
        defining_relations_flat_minimal_mod_radical
        and search_phase != "defining-relation-section"
    ):
        raise ValueError(
            "the minimal defining-relation specialization is section-only"
        )
    if exact_annihilator_prevalidated and not (
        defining_relations_flat_minimal_mod_radical
        and search_phase == "defining-relation-section"
        and truncated_ideal_basis is None
        and truncated_ideal_annihilator is not None
    ):
        raise ValueError(
            "a prevalidated exact annihilator is valid only for the "
            "minimal defining-relation section"
        )
    if exact_quotient_syndromes is not None and not (
        callable(exact_quotient_syndromes)
        and defining_relations_flat_minimal_mod_radical
        and search_phase == "defining-relation-section"
        and truncated_ideal_basis is None
        and truncated_ideal_annihilator is None
        and not exact_annihilator_prevalidated
    ):
        raise ValueError(
            "exact quotient syndromes are valid only for the "
            "minimal defining-relation section"
        )
    if relation_kernel_cache is not None and not (
        isinstance(relation_kernel_cache, GF2LinearMapKernelCache)
        and defining_relations_flat_minimal_mod_radical
        and search_phase == "defining-relation-section"
    ):
        raise ValueError(
            "a relation-kernel cache is valid only for the "
            "minimal defining-relation section"
        )
    counts = tuple(arrow_counts)
    checked = _checked_component_relations(relations, counts)
    max_degree = loewy_length - 1
    if (
        exact_annihilator_prevalidated
        or exact_quotient_syndromes is not None
    ):
        ideal_basis = None
    elif truncated_ideal_basis is None:
        ideal_basis = gf2_component_truncated_ideal_basis(
            checked,
            counts,
            max_degree=max_degree,
        )
    else:
        ideal_basis = gf2_canonical_basis(truncated_ideal_basis)
        ambient = _block_offsets(counts, max_degree)[1]
        if any(row >= 1 << ambient for row in ideal_basis):
            raise ValueError(
                "the supplied truncated ideal basis has the wrong ambient"
            )
    ideal_ambient = _block_offsets(counts, max_degree)[1]
    if exact_quotient_syndromes is not None:
        ideal_annihilator = None
    elif truncated_ideal_annihilator is None:
        if ideal_basis is None:
            raise RuntimeError("the reconstructed ideal basis is missing")
        ideal_annihilator = gf2_nullspace(ideal_basis, ideal_ambient)
    else:
        ideal_annihilator = gf2_canonical_basis(
            truncated_ideal_annihilator
        )
        invalid_annihilator = any(
            row >= 1 << ideal_ambient for row in ideal_annihilator
        )
        if ideal_basis is not None:
            invalid_annihilator = invalid_annihilator or (
                len(ideal_basis) + len(ideal_annihilator) != ideal_ambient
                or any(
                    (row & dual).bit_count() & 1
                    for row in ideal_basis
                    for dual in ideal_annihilator
                )
            )
        if invalid_annihilator:
            raise ValueError(
                "the supplied ideal annihilator is not the exact complement"
            )

    if defining_relations_flat_minimal_mod_radical:
        radical_multiple_basis = None
    else:
        if ideal_basis is None:
            raise RuntimeError("the full-ideal phase needs an ideal basis")
        radical_multiple_basis = _arrow_ideal_multiple_basis(
            ideal_basis,
            counts,
            max_degree=max_degree,
        )
    side_order = {"right": 0, "left": 1}
    syndrome_cache = {0: 0}

    if search_phase != "full-ideal":
        channel_polynomial_rows = {
            module_side: tuple(
                _relation_annihilation_channel_polynomials(
                    components,
                    arrow_counts=counts,
                    max_degree=max_degree,
                    module_side=module_side,
                )
                for components in checked
            )
            for module_side in ("right", "left")
        }
        channel_polynomials = tuple(
            polynomial
            for module_side in ("right", "left")
            for row in channel_polynomial_rows[module_side]
            for polynomial in row
        )
        if exact_quotient_syndromes is None:
            if ideal_annihilator is None:
                raise RuntimeError("the ideal annihilator is missing")
            syndrome_dimension = len(ideal_annihilator)
            syndrome_cache.update(
                _orthogonal_syndrome_batch(
                    channel_polynomials,
                    ideal_annihilator,
                )
            )
        else:
            required_polynomials = tuple(
                dict.fromkeys((0, *channel_polynomials))
            )
            batch = exact_quotient_syndromes(
                required_polynomials
            )
            if not isinstance(batch, GF2QuotientSyndromeBatch):
                raise TypeError(
                    "the quotient-syndrome callback returned the wrong type"
                )
            if (
                not isinstance(batch.dimension, int)
                or isinstance(batch.dimension, bool)
                or batch.dimension < 0
            ):
                raise ValueError(
                    "the quotient-syndrome dimension is invalid"
                )
            syndrome_dimension = batch.dimension
            syndrome_limit = 1 << syndrome_dimension
            for polynomial in required_polynomials:
                syndrome = batch.syndromes.get(polynomial)
                if syndrome is None:
                    raise ValueError(
                        "the quotient-syndrome batch is incomplete"
                    )
                if (
                    not isinstance(syndrome, int)
                    or isinstance(syndrome, bool)
                    or not 0 <= syndrome < syndrome_limit
                ):
                    raise ValueError(
                        "a quotient syndrome lies outside its dimension"
                    )
                syndrome_cache[polynomial] = syndrome
            if syndrome_cache[0]:
                raise ValueError(
                    "the zero polynomial has nonzero quotient syndrome"
                )
        relation_groups: dict[tuple[int, int], list[int]] = {}
        for relation_index, components in enumerate(checked):
            start = components[0][0]
            end = (start + components[0][1]) % 2
            relation_groups.setdefault((start, end), []).append(
                relation_index
            )
        section_blocks = []
        for module_side in ("right", "left"):
            side_channel_rows = channel_polynomial_rows[module_side]
            for (start, end), relation_indices in sorted(
                relation_groups.items()
            ):
                source_polynomials = tuple(
                    _component_polynomial(
                        checked[relation_index],
                        counts,
                        max_degree=loewy_length,
                    )
                    for relation_index in relation_indices
                )
                annihilation_columns = []
                for relation_index in relation_indices:
                    column = 0
                    coordinate = 0
                    for polynomial in side_channel_rows[relation_index]:
                        column |= (
                            syndrome_cache[polynomial] << coordinate
                        )
                        coordinate += syndrome_dimension
                    annihilation_columns.append(column)
                checked_annihilation_columns = tuple(
                    annihilation_columns
                )
                if defining_relations_flat_minimal_mod_radical:
                    block = _minimal_relation_section_block_from_columns(
                        module_side=module_side,
                        start=start,
                        end=end,
                        source_polynomials=source_polynomials,
                        annihilation_columns=checked_annihilation_columns,
                        arrow_counts=counts,
                        loewy_length=loewy_length,
                        kernel_cache=relation_kernel_cache,
                    )
                else:
                    if radical_multiple_basis is None:
                        raise RuntimeError(
                            "the radical-multiple basis was not constructed"
                        )
                    block = _relation_socle_block_from_columns(
                        module_side=module_side,
                        start=start,
                        end=end,
                        source_polynomials=source_polynomials,
                        annihilation_columns=checked_annihilation_columns,
                        radical_multiple_basis=radical_multiple_basis,
                        arrow_counts=counts,
                        loewy_length=loewy_length,
                        rank_scope="defining-relation-section",
                    )
                if block is not None:
                    section_blocks.append(block)
        section_blocks.sort(
            key=lambda block: (
                side_order[block.module_side],
                block.relation_start,
                block.relation_end,
            )
        )
        section_certificate = GF2RelationSocleRecurrenceCertificate(
            loewy_length=loewy_length,
            blocks=tuple(section_blocks),
            search_scope="defining-relation-section",
        )
        if (
            search_phase == "defining-relation-section"
            or section_certificate.closes_prescribed_profile
        ):
            return section_certificate

    if radical_multiple_basis is None:
        raise RuntimeError("the full-ideal phase needs radical multiples")
    if ideal_basis is None:
        raise RuntimeError("the full-ideal phase needs an ideal basis")
    endpoint_basis = _ideal_basis_by_endpoint(
        ideal_basis,
        counts,
        max_degree=max_degree,
    )
    cutoff_basis = {
        (start, (start + loewy_length) % 2): tuple(
            _embed(
                counts,
                loewy_length,
                loewy_length,
                start,
                1 << path_index,
            )
            for path_index in range(
                len(
                    bipartite_words(
                        counts,
                        start,
                        loewy_length,
                    )
                )
            )
        )
        for start in (0, 1)
    }

    def blocks_for(
        endpoints: Sequence[tuple[int, int]],
    ) -> tuple[GF2RelationSocleRecurrenceBlock, ...]:
        blocks = []
        for module_side in ("right", "left"):
            for start, end in endpoints:
                block = _relation_socle_block(
                    module_side=module_side,
                    start=start,
                    end=end,
                    low_source_basis=endpoint_basis.get(
                        (start, end),
                        (),
                    ),
                    cutoff_source_basis=cutoff_basis.get(
                        (start, end),
                        (),
                    ),
                    arrow_counts=counts,
                    ideal_annihilator=ideal_annihilator,
                    radical_multiple_basis=radical_multiple_basis,
                    max_degree=max_degree,
                    loewy_length=loewy_length,
                    syndrome_cache=syndrome_cache,
                )
                if block is not None:
                    blocks.append(block)
        blocks.sort(
            key=lambda block: (
                side_order[block.module_side],
                block.relation_start,
                block.relation_end,
            )
        )
        return tuple(blocks)

    self_blocks = blocks_for(((0, 0), (1, 1)))
    if self_blocks:
        return GF2RelationSocleRecurrenceCertificate(
            loewy_length=loewy_length,
            blocks=self_blocks,
            search_scope="full-ideal-self-endpoints",
        )
    return GF2RelationSocleRecurrenceCertificate(
        loewy_length=loewy_length,
        blocks=blocks_for(((0, 1), (1, 0))),
        search_scope="full-ideal-all-endpoints",
    )


def gf2_component_relation_socle_recurrence_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    search_phase: Literal[
        "complete",
        "defining-relation-section",
        "full-ideal",
    ] = "complete",
) -> GF2RelationSocleRecurrenceCertificate:
    """Find exact relation-socle recurrences over ``GF(2)``.

    The calculation is exact in the quotient obtained by imposing
    ``J^loewy_length=0``. Therefore a closing certificate for an asserted
    Loewy profile means: either the presentation does not realize that
    profile, or the indicated same-side recurrence cycle forces infinite
    global dimension. ``search_phase`` may expose either exact positive
    sub-screen separately; a negative phase result has force only within that
    named search scope.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        search_phase=search_phase,
    )


def gf2_component_relation_socle_recurrence_from_exact_ideal(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    truncated_ideal_basis: Sequence[int],
    truncated_ideal_annihilator: Sequence[int],
    search_phase: Literal[
        "complete",
        "defining-relation-section",
        "full-ideal",
    ] = "complete",
) -> GF2RelationSocleRecurrenceCertificate:
    """Use an already established exact truncated ideal for the same relations.

    This optimized boundary is intended for
    :func:`filtered_tail_action.filtered_ideal_class_space`, which has already
    computed both values from the exact relation ideal. Passing data from a
    different ideal violates the function's precondition. Durable artifact
    validation should use the reconstructing wrapper. Phase-specific negative
    results are operational only and must not be recorded as complete
    nonclosure evidence.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        truncated_ideal_basis=truncated_ideal_basis,
        truncated_ideal_annihilator=truncated_ideal_annihilator,
        search_phase=search_phase,
    )


def gf2_component_flat_minimal_relation_section_recurrence_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
) -> GF2RelationSocleRecurrenceCertificate:
    """Test a caller-certified minimal defining-relation section.

    The defining rows must map to a basis of ``I/(JI+IJ)`` by an independent
    certificate. Terminal flatness alone does not imply that condition:
    cancellations among radical multiples can make a lifted homogeneous
    relation decomposable. The specialization is not valid for an arbitrary
    or merely associated-graded-minimal relation list; use
    :func:`gf2_component_relation_socle_recurrence_certificate` there.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        search_phase="defining-relation-section",
        defining_relations_flat_minimal_mod_radical=True,
    )


def gf2_component_flat_minimal_relation_section_recurrence_from_exact_ideal(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    truncated_ideal_basis: Sequence[int],
    truncated_ideal_annihilator: Sequence[int],
) -> GF2RelationSocleRecurrenceCertificate:
    """Use exact ideal data for a caller-certified minimal relation section.

    Besides the independently certified minimality precondition, the supplied
    basis and annihilator must belong to the same filtered relation ideal.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        truncated_ideal_basis=truncated_ideal_basis,
        truncated_ideal_annihilator=truncated_ideal_annihilator,
        search_phase="defining-relation-section",
        defining_relations_flat_minimal_mod_radical=True,
    )


def gf2_component_flat_minimal_relation_section_recurrence_from_exact_annihilator(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    truncated_ideal_annihilator: Sequence[int],
) -> GF2RelationSocleRecurrenceCertificate:
    """Use a caller-certified exact annihilator for a minimal relation section.

    The supplied annihilator must be the exact orthogonal complement of the
    truncated ideal generated by ``relations``, and minimality modulo
    ``JI+IJ`` must be certified separately. This avoids reconstructing a large
    ideal basis only when both preconditions are already established.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        truncated_ideal_annihilator=truncated_ideal_annihilator,
        search_phase="defining-relation-section",
        defining_relations_flat_minimal_mod_radical=True,
        exact_annihilator_prevalidated=True,
    )


def gf2_component_flat_minimal_relation_section_recurrence_from_exact_quotient_syndromes(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    *,
    loewy_length: int,
    quotient_syndromes: Callable[
        [Sequence[int]],
        GF2QuotientSyndromeBatch,
    ],
    relation_kernel_cache: GF2LinearMapKernelCache | None = None,
) -> GF2RelationSocleRecurrenceCertificate:
    """Use a caller-certified exact quotient map for a minimal section.

    The callback must be linear and have kernel equal to the exact truncated
    relation ideal. Its result carries the quotient dimension explicitly so
    independent arrow-product channels retain disjoint coordinates. This
    boundary is for exact ideal classifiers that have already certified both
    the quotient map and independence of the displayed relations modulo
    ``JI+IJ``. An optional kernel cache memoizes only the exact
    coefficient-map calculation; eviction merely recomputes it.
    """

    return _gf2_component_relation_socle_recurrence_certificate(
        relations,
        arrow_counts,
        loewy_length=loewy_length,
        search_phase="defining-relation-section",
        defining_relations_flat_minimal_mod_radical=True,
        exact_quotient_syndromes=quotient_syndromes,
        relation_kernel_cache=relation_kernel_cache,
    )
