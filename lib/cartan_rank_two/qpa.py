"""QPA construction from exact binary bipartite relation encodings."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Sequence

import qpa as qpa_engine

from .filtered import GF2BipartiteTailSlot, gf2_filtered_tail_targets
from .filtered_tail_rank import FilteredTailSlot
from .flags import BipartiteArrowCounts, BipartiteDualLayer, bipartite_words
from .gf2 import gf2_canonical_basis


GF2RelationComponent = tuple[int, int, int]
GF2RelationComponents = tuple[GF2RelationComponent, ...]


@dataclass(frozen=True)
class GF2QPACompositionPairing:
    """Exact scalar composition pairing between two QPA modules."""

    forward_hom_dimension: int
    backward_hom_dimension: int
    rank: int

    def to_dict(self) -> dict[str, int]:
        """Return the compact durable-certificate representation."""

        return {
            "forward_hom_dimension": self.forward_hom_dimension,
            "backward_hom_dimension": self.backward_hom_dimension,
            "rank": self.rank,
        }


def _gf2_qpa_matrices(value: Any) -> list[list[list[int]]]:
    matrices = []
    for matrix in value:
        rows = []
        for row in matrix:
            entries = []
            for entry in row:
                representative = entry.representative
                if representative not in (0, 1):
                    raise RuntimeError(
                        f"unexpected GF(2) scalar {entry!r}"
                    )
                entries.append(int(representative))
            rows.append(entries)
        matrices.append(rows)
    return matrices


def gf2_qpa_composition_pairing(
    source: Any,
    target: Any,
) -> GF2QPACompositionPairing:
    """Compute the scalar composition-pairing rank for a QPA brick.

    The rows are maps ``source -> target`` and the columns are maps
    ``target -> source``. Every composition must be zero or the identity of
    ``source``; otherwise the declared source is not certified as a brick in
    the required sense and the function raises.
    """

    forward = source.hom_basis_to(target)
    backward = target.hom_basis_to(source)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    identity = _gf2_qpa_matrices(source.identity().vertex_matrices)
    zero = _gf2_qpa_matrices(source.identity().zero().vertex_matrices)
    rows = []
    for embedding in forward:
        encoded = 0
        for index, retraction in enumerate(backward):
            composition = _gf2_qpa_matrices(
                embedding.compose(retraction).vertex_matrices
            )
            if composition == zero:
                scalar = 0
            elif composition == identity:
                scalar = 1
            else:
                raise RuntimeError(
                    "a QPA composition is not scalar on the source module"
                )
            encoded |= scalar << index
        rows.append(encoded)
    return GF2QPACompositionPairing(
        forward_hom_dimension=len(forward),
        backward_hom_dimension=len(backward),
        rank=len(gf2_canonical_basis(rows)),
    )


def gf2_filtered_relation_components(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
) -> tuple[GF2RelationComponents, ...]:
    """Encode a filtered minimal relation basis as path-bit components."""

    targets = gf2_filtered_tail_targets(slots, tail_bits)
    relations = []
    for degree in range(2, len(minimal_relations) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal_relations[degree - 1][start]
            ):
                components = [(start, degree, int(leading))]
                target = int(
                    targets.get((degree, start, relation_index), 0)
                )
                if target:
                    components.append((start, degree + 2, target))
                relations.append(tuple(components))
    return tuple(relations)


def gf2_multi_filtered_relation_components(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    tail_bits: int,
) -> tuple[GF2RelationComponents, ...]:
    """Encode arbitrary same-parity filtered tails by path-degree blocks.

    Unlike :func:`gf2_filtered_relation_components`, this accepts the complete
    multi-jump coordinates returned by
    :func:`cartan_rank_two.filtered_tail_rank.gf2_same_parity_tail_slots`.
    Every selected representative is added to its own target-degree block;
    representatives in the same block are combined over ``GF(2)``.
    """

    try:
        raw_minimal = tuple(minimal_relations)
        if not raw_minimal or any(
            len(layer) != 2 for layer in raw_minimal
        ):
            raise ValueError(
                "minimal relation layers must be nonempty and bipartite"
            )
        minimal = tuple(
            (tuple(layer[0]), tuple(layer[1])) for layer in raw_minimal
        )
    except (IndexError, TypeError) as error:
        raise ValueError(
            "minimal relation layers must be bipartite"
        ) from error
    try:
        slots = tuple(slots)
    except TypeError as error:
        raise ValueError("multi-jump slots must be a sequence") from error
    if (
        not isinstance(tail_bits, int)
        or isinstance(tail_bits, bool)
        or not 0 <= tail_bits < 1 << len(slots)
    ):
        raise ValueError("the tail vector lies outside its coordinate space")
    if any(minimal[0]):
        raise ValueError("degree-one minimal relations are not allowed")

    coordinates = set()
    targets: dict[tuple[int, int, int], dict[int, int]] = {}
    for slot_index, slot in enumerate(slots):
        if not isinstance(slot, FilteredTailSlot):
            raise ValueError(
                "multi-jump slots must be FilteredTailSlot values"
            )
        coordinate = (
            slot.degree,
            slot.start,
            slot.relation_index,
            slot.target_degree,
            slot.target_index,
        )
        if coordinate in coordinates:
            raise ValueError("multi-jump tail coordinates are duplicated")
        coordinates.add(coordinate)
        if (
            slot.start not in (0, 1)
            or not 2 <= slot.degree < slot.target_degree <= len(minimal)
            or (slot.target_degree - slot.degree) % 2
            or not 0
            <= slot.relation_index
            < len(minimal[slot.degree - 1][slot.start])
            or slot.relation
            != minimal[slot.degree - 1][slot.start][slot.relation_index]
            or not isinstance(slot.target_index, int)
            or isinstance(slot.target_index, bool)
            or slot.target_index < 0
            or not isinstance(slot.target_representative, int)
            or isinstance(slot.target_representative, bool)
            or slot.target_representative <= 0
        ):
            raise ValueError("a multi-jump tail slot is inconsistent")
        if tail_bits >> slot_index & 1:
            key = (slot.degree, slot.start, slot.relation_index)
            by_degree = targets.setdefault(key, {})
            by_degree[slot.target_degree] = (
                by_degree.get(slot.target_degree, 0)
                ^ slot.target_representative
            )

    relations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                if (
                    not isinstance(leading, int)
                    or isinstance(leading, bool)
                    or leading <= 0
                ):
                    raise ValueError("a minimal relation vector is invalid")
                components = [(start, degree, leading)]
                components.extend(
                    (start, target_degree, bits)
                    for target_degree, bits in sorted(
                        targets.get(
                            (degree, start, relation_index),
                            {},
                        ).items()
                    )
                    if bits
                )
                relations.append(tuple(components))
    return tuple(relations)


@dataclass(frozen=True)
class GF2MultiFilteredRelationEncoder:
    """Validated affine relation template for repeated tail evaluations."""

    leading_relations: tuple[GF2RelationComponents, ...]
    slot_effects: tuple[tuple[int, int, int], ...]

    def relations_at(
        self,
        tail_bits: int,
    ) -> tuple[GF2RelationComponents, ...]:
        """Evaluate the prepared relation template at one tail vector."""

        if (
            not isinstance(tail_bits, int)
            or isinstance(tail_bits, bool)
            or not 0 <= tail_bits < 1 << len(self.slot_effects)
        ):
            raise ValueError("the tail vector lies outside its coordinate space")
        targets: dict[int, dict[int, int]] = {}
        remaining = tail_bits
        while remaining:
            bit = remaining & -remaining
            relation_index, target_degree, target_bits = self.slot_effects[
                bit.bit_length() - 1
            ]
            by_degree = targets.setdefault(relation_index, {})
            by_degree[target_degree] = (
                by_degree.get(target_degree, 0) ^ target_bits
            )
            remaining ^= bit
        return tuple(
            (
                *leading,
                *(
                    (leading[0][0], target_degree, bits)
                    for target_degree, bits in sorted(
                        targets.get(relation_index, {}).items()
                    )
                    if bits
                ),
            )
            for relation_index, leading in enumerate(
                self.leading_relations
            )
        )


def gf2_prepare_multi_filtered_relation_encoder(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
) -> GF2MultiFilteredRelationEncoder:
    """Validate one multi-jump relation family for repeated evaluation."""

    try:
        checked_minimal = tuple(minimal_relations)
    except TypeError as error:
        raise ValueError(
            "minimal relation layers must be bipartite"
        ) from error
    try:
        checked_slots = tuple(slots)
    except TypeError as error:
        raise ValueError("multi-jump slots must be a sequence") from error
    leading_relations = gf2_multi_filtered_relation_components(
        checked_minimal,
        checked_slots,
        0,
    )
    slot_effects = []
    for slot_index in range(len(checked_slots)):
        selected = gf2_multi_filtered_relation_components(
            checked_minimal,
            checked_slots,
            1 << slot_index,
        )
        changed = tuple(
            relation_index
            for relation_index, (leading, lifted) in enumerate(
                zip(leading_relations, selected, strict=True)
            )
            if lifted != leading
        )
        if len(changed) != 1:
            raise RuntimeError("one tail coordinate changed multiple relations")
        relation_index = changed[0]
        new_components = selected[relation_index][
            len(leading_relations[relation_index]) :
        ]
        if len(new_components) != 1:
            raise RuntimeError("one tail coordinate changed multiple degrees")
        _start, target_degree, target_bits = new_components[0]
        slot_effects.append(
            (relation_index, target_degree, target_bits)
        )
    return GF2MultiFilteredRelationEncoder(
        leading_relations=leading_relations,
        slot_effects=tuple(slot_effects),
    )


def _normalized_names(
    arrow_counts: BipartiteArrowCounts,
    names_by_start: Sequence[Sequence[str]] | None,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if names_by_start is None:
        return (
            tuple(f"x{index}" for index in range(arrow_counts[0])),
            tuple(f"y{index}" for index in range(arrow_counts[1])),
        )
    names = tuple(tuple(row) for row in names_by_start)
    if len(names) != 2 or tuple(map(len, names)) != tuple(arrow_counts):
        raise ValueError("arrow names do not match the bipartite arrow counts")
    if len(set((*names[0], *names[1]))) != sum(arrow_counts):
        raise ValueError("arrow names must be pairwise distinct")
    return names


@lru_cache(maxsize=None)
def _qpa_context(
    arrow_counts: BipartiteArrowCounts,
    names_by_start: tuple[tuple[str, ...], tuple[str, ...]],
) -> tuple[Any, dict[str, Any]]:
    arrows = [
        ("v0", "v1", name) for name in names_by_start[0]
    ] + [
        ("v1", "v0", name) for name in names_by_start[1]
    ]
    parent = qpa_engine.PathAlgebra(
        qpa_engine.Field.prime(2),
        qpa_engine.Quiver(["v0", "v1"], arrows),
    )
    generators = {
        name: parent.generator(name)
        for names in names_by_start
        for name in names
    }
    return parent, generators


@lru_cache(maxsize=None)
def _qpa_path_element(
    arrow_counts: BipartiteArrowCounts,
    names_by_start: tuple[tuple[str, ...], tuple[str, ...]],
    start: int,
    word: tuple[int, ...],
) -> Any:
    _parent, generators = _qpa_context(arrow_counts, names_by_start)
    if not word:
        raise ValueError("relation components must have positive path degree")
    vertex = start
    names = []
    for arrow_index in word:
        if arrow_index < 0 or arrow_index >= arrow_counts[vertex]:
            raise ValueError("path word contains an out-of-range arrow")
        names.append(names_by_start[vertex][arrow_index])
        vertex = 1 - vertex
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def _qpa_relation_element(
    relation: Sequence[GF2RelationComponent],
    arrow_counts: BipartiteArrowCounts,
    names_by_start: tuple[tuple[str, ...], tuple[str, ...]],
) -> Any:
    terms = []
    endpoint = None
    for start, degree, bits in relation:
        if start not in (0, 1) or degree <= 0 or bits < 0:
            raise ValueError("invalid relation component")
        words = bipartite_words(arrow_counts, start, degree)
        if bits >= 1 << len(words):
            raise ValueError("relation component lies outside its path block")
        component_endpoint = (start, (start + degree) % 2)
        if endpoint is None:
            endpoint = component_endpoint
        elif endpoint != component_endpoint:
            raise ValueError("relation components have different endpoints")
        for word_index, word in enumerate(words):
            if bits >> word_index & 1:
                terms.append(
                    _qpa_path_element(
                        arrow_counts,
                        names_by_start,
                        start,
                        word,
                    )
                )
    if not terms:
        raise ValueError("a defining relation cannot be zero")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def gf2_bipartite_qpa_quotient(
    relations: Sequence[Sequence[GF2RelationComponent]],
    arrow_counts: BipartiteArrowCounts,
    *,
    names_by_start: Sequence[Sequence[str]] | None = None,
) -> Any:
    """Build the exact ``GF(2)`` QPA quotient encoded by relation components.

    Paths use the repository's left-to-right multiplication convention.  A
    component ``(start, degree, bits)`` is the indicated binary combination
    of lexicographically ordered alternating paths.
    """

    counts = tuple(int(value) for value in arrow_counts)
    if len(counts) != 2 or min(counts) <= 0:
        raise ValueError("arrow counts must be a positive pair")
    names = _normalized_names(counts, names_by_start)
    qpa_relations = [
        _qpa_relation_element(relation, counts, names)
        for relation in relations
    ]
    parent, _generators = _qpa_context(counts, names)
    return parent.quotient(qpa_relations)


def gf2_filtered_bipartite_qpa_quotient(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[GF2BipartiteTailSlot],
    tail_bits: int,
    arrow_counts: BipartiteArrowCounts,
    *,
    names_by_start: Sequence[Sequence[str]] | None = None,
) -> Any:
    """Build a QPA quotient directly from a maintained filtered encoding."""

    return gf2_bipartite_qpa_quotient(
        gf2_filtered_relation_components(
            minimal_relations,
            slots,
            tail_bits,
        ),
        arrow_counts,
        names_by_start=names_by_start,
    )


def gf2_multi_filtered_bipartite_qpa_quotient(
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    tail_bits: int,
    arrow_counts: BipartiteArrowCounts,
    *,
    names_by_start: Sequence[Sequence[str]] | None = None,
) -> Any:
    """Build a QPA quotient from complete same-parity multi-jump tails."""

    return gf2_bipartite_qpa_quotient(
        gf2_multi_filtered_relation_components(
            minimal_relations,
            slots,
            tail_bits,
        ),
        arrow_counts,
        names_by_start=names_by_start,
    )
