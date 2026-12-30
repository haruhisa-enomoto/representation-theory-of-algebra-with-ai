"""Configured exact cover and filtered-action workflow for binary D24 boxes."""

from __future__ import annotations

import collections
import itertools
import platform
import time
from dataclasses import asdict, dataclass
from functools import lru_cache

from . import (
    bipartite_words,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_inverse_columns,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_transpose_columns,
)
from .d24_multitail import (
    ARROWS,
    GROUP_ORDER,
    all_same_parity_tail_slots,
    block_offsets,
    classify,
    deserialize_signature,
    embed,
    filtered_relation_components,
    multiplier_words,
    multiply_block,
    row_templates,
    serialize_signature,
    transform_signature,
    truncated_dimension,
)


ZERO_RADICAL_DEGREE = 7
MAX_PATH_DEGREE = 6
LIFT_DEGREES = (3, 5)


@dataclass(frozen=True)
class D24MultiTailProfile:
    """Exact finite-cover configuration for one `(2,2)` D24 profile."""

    label: str
    short_name: str
    layers: tuple[tuple[int, int], ...]
    raw_flags: int
    homogeneous_orbits: int
    complete_cover: int
    tail_slot_distribution: tuple[tuple[int, int], ...]
    capacity_schema: str
    census_schema: str
    filtered_schema: str
    filtered_summary_schema: str


P117_PROFILE = D24MultiTailProfile(
    label="D24-S04-(2,2)-P117",
    short_name="S04 P117",
    layers=((2, 2), (3, 2), (3, 3), (1, 3), (1, 1), (0, 1)),
    raw_flags=2_421,
    homogeneous_orbits=129,
    complete_cover=125_440,
    tail_slot_distribution=((9, 13), (10, 116)),
    capacity_schema="rank-two-dimension24-p117-s04-gf2-capacity-v1",
    census_schema="rank-two-dimension24-p117-s04-gf2-staged-census-v1",
    filtered_schema=(
        "rank-two-dimension24-p117-s04-gf2-filtered-orbits-v1"
    ),
    filtered_summary_schema=(
        "rank-two-dimension24-p117-s04-gf2-filtered-summary-v1"
    ),
)


def toggle(values, item):
    if item in values:
        values.remove(item)
    else:
        values.add(item)


def identity_arrow_images():
    return tuple(
        tuple(((index,),) for index in range(ARROWS[start]))
        for start in (0, 1)
    )


def linear_arrow_images(g0, g1):
    answer = []
    for dual_matrix in (g0, g1):
        matrix = gf2_transpose_columns(gf2_inverse_columns(dual_matrix))
        answer.append(
            tuple(
                tuple(
                    (index,)
                    for index in range(len(matrix))
                    if column >> index & 1
                )
                for column in matrix
            )
        )
    return tuple(answer)


def lift_arrow_images(start, arrow_index, degree, lift):
    images = [
        [((index,),) for index in range(ARROWS[vertex])]
        for vertex in (0, 1)
    ]
    lifted = set(images[start][arrow_index])
    for word_index, word in enumerate(
        bipartite_words(ARROWS, start, degree)
    ):
        if lift >> word_index & 1:
            toggle(lifted, word)
    images[start][arrow_index] = tuple(sorted(lifted))
    return tuple(tuple(row) for row in images)


@lru_cache(maxsize=None)
def transformed_word(start, word, arrow_images):
    partial = {()}
    vertex = start
    for arrow_index in word:
        next_partial = set()
        for prefix in partial:
            for image_word in arrow_images[vertex][arrow_index]:
                combined = prefix + image_word
                if len(combined) <= MAX_PATH_DEGREE:
                    toggle(next_partial, combined)
        partial = next_partial
        vertex = 1 - vertex
    return tuple(sorted(partial))


@lru_cache(maxsize=None)
def word_lookup(start, degree):
    return {
        word: index
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
    }


def transform_relations(relations, arrow_images):
    transformed = []
    for relation in relations:
        blocks = collections.defaultdict(int)
        relation_start = int(relation[0][0])
        for start, degree, bits in relation:
            if int(start) != relation_start:
                raise RuntimeError("relation components changed source")
            for word_index, word in enumerate(
                bipartite_words(ARROWS, int(start), int(degree))
            ):
                if not int(bits) >> word_index & 1:
                    continue
                for image_word in transformed_word(
                    int(start),
                    word,
                    arrow_images,
                ):
                    target_degree = len(image_word)
                    blocks[target_degree] ^= 1 << word_lookup(
                        relation_start,
                        target_degree,
                    )[image_word]
        components = tuple(
            (relation_start, degree, bits)
            for degree, bits in sorted(blocks.items())
            if bits
        )
        if not components:
            raise RuntimeError("a transformed defining relation vanished")
        transformed.append(components)
    return tuple(transformed)


def reduced_binary_span(vectors):
    basis = {}
    for vector in vectors:
        value = int(vector)
        while value:
            pivot = value.bit_length() - 1
            row = basis.get(pivot)
            if row is None:
                basis[pivot] = value
                break
            value ^= row
    for pivot in sorted(basis):
        row = basis[pivot]
        for old_pivot in tuple(basis):
            if old_pivot > pivot and basis[old_pivot] >> pivot & 1:
                basis[old_pivot] ^= row
    return tuple(basis[pivot] for pivot in sorted(basis, reverse=True))


def truncated_ideal_signature(relations):
    """Canonical ideal row space in paths of degrees two through six."""

    rows = []
    for relation in relations:
        relation_start, leading_degree, _bits = relation[0]
        for left_word, right_word in multiplier_words(
            int(relation_start),
            int(leading_degree),
            MAX_PATH_DEGREE,
        ):
            row = 0
            added_degree = len(left_word) + len(right_word)
            for start, degree, bits in relation:
                target_degree = int(degree) + added_degree
                if target_degree > MAX_PATH_DEGREE:
                    continue
                new_start, checked_degree, product = multiply_block(
                    int(bits),
                    int(start),
                    int(degree),
                    left_word,
                    right_word,
                )
                if checked_degree != target_degree:
                    raise RuntimeError("ideal product degree changed")
                row ^= embed(
                    MAX_PATH_DEGREE,
                    target_degree,
                    new_start,
                    product,
                )
            if row:
                rows.append(row)
    return reduced_binary_span(rows)


def truncated_quotient_dimension(ideal_signature):
    return (
        2
        + sum(ARROWS)
        + block_offsets(MAX_PATH_DEGREE)[1]
        - len(ideal_signature)
    )


def annihilator_signature(ideal_signature):
    """Return the canonical orthogonal complement of an RREF ideal basis."""

    ambient = block_offsets(MAX_PATH_DEGREE)[1]
    pivot_rows = {
        int(row).bit_length() - 1: int(row) for row in ideal_signature
    }
    if len(pivot_rows) != len(ideal_signature):
        raise RuntimeError("ideal signature has repeated pivots")
    pivot_mask = sum(1 << pivot for pivot in pivot_rows)
    for pivot, row in pivot_rows.items():
        if row & pivot_mask != 1 << pivot:
            raise RuntimeError("ideal signature is not reduced")
    free = tuple(
        coordinate
        for coordinate in range(ambient)
        if not pivot_mask >> coordinate & 1
    )
    basis = gf2_canonical_basis(
        (1 << coordinate)
        ^ sum(
            1 << pivot
            for pivot, row in pivot_rows.items()
            if row >> coordinate & 1
        )
        for coordinate in free
    )
    if len(basis) + len(ideal_signature) != ambient:
        raise RuntimeError("ideal annihilator has the wrong dimension")
    if any(
        (row & vector).bit_count() % 2
        for row in ideal_signature
        for vector in basis
    ):
        raise RuntimeError("ideal annihilator verification failed")
    return basis


def path_action_columns(arrow_images):
    """Return the filtered arrow action on paths of degrees two through six."""

    offsets, ambient = block_offsets(MAX_PATH_DEGREE)
    columns = [0] * ambient
    for degree in range(2, MAX_PATH_DEGREE + 1):
        for start in (0, 1):
            offset, width = offsets[(degree, start)]
            words = bipartite_words(ARROWS, start, degree)
            if len(words) != width:
                raise RuntimeError("path block width changed")
            for word_index, word in enumerate(words):
                image = 0
                for image_word in transformed_word(
                    start,
                    word,
                    arrow_images,
                ):
                    target_degree = len(image_word)
                    image ^= embed(
                        MAX_PATH_DEGREE,
                        target_degree,
                        start,
                        1
                        << word_lookup(start, target_degree)[image_word],
                    )
                columns[offset + word_index] = image
    return tuple(columns)


def inverse_transpose_columns(columns):
    dimension = len(columns)
    matrix_rows = [0] * dimension
    for source, column in enumerate(columns):
        if column < 0 or column >= 1 << dimension:
            raise ValueError("path action lies outside its ambient space")
        value = int(column)
        while value:
            low_bit = value & -value
            target = low_bit.bit_length() - 1
            matrix_rows[target] |= 1 << source
            value ^= low_bit
    rows = [
        row | (1 << (dimension + index))
        for index, row in enumerate(matrix_rows)
    ]
    for pivot in range(dimension):
        hit = next(
            (
                row_index
                for row_index in range(pivot, dimension)
                if rows[row_index] >> pivot & 1
            ),
            None,
        )
        if hit is None:
            raise RuntimeError("filtered path action is singular")
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        pivot_row = rows[pivot]
        for row_index in range(dimension):
            if row_index != pivot and rows[row_index] >> pivot & 1:
                rows[row_index] ^= pivot_row
    left_mask = (1 << dimension) - 1
    if any(
        row & left_mask != 1 << index
        for index, row in enumerate(rows)
    ):
        raise RuntimeError("filtered path inverse failed")
    return tuple(row >> dimension for row in rows)


def apply_columns(columns, value):
    answer = 0
    remaining = int(value)
    while remaining:
        low_bit = remaining & -remaining
        answer ^= columns[low_bit.bit_length() - 1]
        remaining ^= low_bit
    return answer


def compose_columns(left, right):
    return tuple(gf2_apply_linear_map(left, column) for column in right)


def compose_group_elements(left, right):
    return (
        compose_columns(left[0], right[0]),
        compose_columns(left[1], right[1]),
    )


def generated_subgroup(generators):
    identity = ((1, 2), (1, 2))
    subgroup = {identity}
    changed = True
    while changed:
        changed = False
        for left in tuple(subgroup):
            for right in generators:
                for product in (
                    compose_group_elements(left, right),
                    compose_group_elements(right, left),
                ):
                    if product not in subgroup:
                        subgroup.add(product)
                        changed = True
    return frozenset(subgroup)


def generator_rows(signature, nonzero_signature):
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")
    stabilizer = tuple(
        (g0, g1)
        for g0, g1 in group
        if transform_signature(nonzero_signature, g0, g1)
        == nonzero_signature
    )
    selected = []
    for element in stabilizer:
        if element in generated_subgroup(selected):
            continue
        selected.append(element)
        if len(generated_subgroup(selected)) == len(stabilizer):
            break
    if generated_subgroup(selected) != frozenset(stabilizer):
        raise RuntimeError("failed to generate the homogeneous stabilizer")

    identity = identity_arrow_images()
    rows = []
    for index, (g0, g1) in enumerate(selected, start=1):
        images = linear_arrow_images(g0, g1)
        if images == identity:
            raise RuntimeError("identity entered stabilizer generators")
        rows.append(
            {
                "name": f"homogeneous-{index}",
                "kind": "homogeneous_stabilizer",
                "arrow_images": images,
            }
        )

    for degree in LIFT_DEGREES:
        for start in (0, 1):
            lifts = gf2_primal_representatives_dual_to(
                signature[degree - 1][start],
                len(bipartite_words(ARROWS, start, degree)),
            )
            for arrow_index in range(ARROWS[start]):
                for lift_index, lift in enumerate(lifts):
                    rows.append(
                        {
                            "name": (
                                f"lift-d{degree}-s{start}-a{arrow_index}-"
                                f"q{lift_index}"
                            ),
                            "kind": "filtered_arrow_lift",
                            "degree": degree,
                            "start": start,
                            "arrow_index": arrow_index,
                            "quotient_basis_index": lift_index,
                            "lift_bits": lift,
                            "arrow_images": lift_arrow_images(
                                start,
                                arrow_index,
                                degree,
                                lift,
                            ),
                        }
                    )
    return tuple(rows), len(stabilizer), len(selected)


def connected_components(adjacency):
    seen = set()
    answer = []
    for seed in range(len(adjacency)):
        if seed in seen:
            continue
        stack = [seed]
        seen.add(seed)
        component = []
        while stack:
            current = stack.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def serializable_images(images):
    return [
        [[list(word) for word in arrow_image] for arrow_image in row]
        for row in images
    ]


def build_filtered_orbit(
    profile: D24MultiTailProfile,
    census: dict,
    orbit: int,
    *,
    source: str,
    generator_limit: int | None = None,
) -> dict:
    """Build the exact filtered-arrow action for one homogeneous orbit."""

    started = time.perf_counter()
    if census["label"] != profile.label or not census["complete"]:
        raise RuntimeError("census has incompatible configured scope")
    try:
        source_orbit = next(
            row
            for row in census["orbits"]
            if int(row["homogeneous_orbit"]) == orbit
        )
    except StopIteration as error:
        raise ValueError("requested homogeneous orbit is unavailable") from error

    nonzero_signature = deserialize_signature(source_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = all_same_parity_tail_slots(signature, minimal)
    exact_tails = tuple(
        int(tail) for tail in source_orbit["terminal_flat_tails"]
    )

    signature_to_tails = collections.defaultdict(list)
    for tail in exact_tails:
        ideal = truncated_ideal_signature(
            filtered_relation_components(minimal, slots, tail)
        )
        if truncated_quotient_dimension(ideal) != 24:
            raise RuntimeError("terminal tail is not dimension 24 in KQ/J^7")
        signature_to_tails[ideal].append(tail)
    ideal_signatures = tuple(sorted(signature_to_tails))
    equality_classes = tuple(
        tuple(sorted(signature_to_tails[value]))
        for value in ideal_signatures
    )
    class_representatives = tuple(row[0] for row in equality_classes)
    annihilator_signatures = tuple(
        annihilator_signature(ideal) for ideal in ideal_signatures
    )
    annihilator_index = {
        value: index for index, value in enumerate(annihilator_signatures)
    }
    if len(annihilator_index) != len(ideal_signatures):
        raise RuntimeError("distinct ideals acquired the same annihilator")

    generators, stabilizer_order, stabilizer_generator_count = generator_rows(
        signature,
        nonzero_signature,
    )
    selected_generators = generators
    if generator_limit is not None:
        if generator_limit <= 0:
            raise ValueError("--generator-limit must be positive")
        selected_generators = generators[:generator_limit]

    adjacency = [set() for _row in equality_classes]
    action_rows = []
    for generator_index, generator in enumerate(
        selected_generators,
        start=1,
    ):
        generator_started = time.perf_counter()
        dual_action = inverse_transpose_columns(
            path_action_columns(generator["arrow_images"])
        )
        permutation = []
        for class_index, annihilator in enumerate(annihilator_signatures):
            target_signature = gf2_canonical_basis(
                apply_columns(dual_action, vector)
                for vector in annihilator
            )
            target_index = annihilator_index.get(target_signature)
            if target_index is None:
                raise RuntimeError(
                    f"{generator['name']} moved class {class_index} "
                    "outside the exact configured normal-form cover"
                )
            permutation.append(target_index)
            adjacency[class_index].add(target_index)
            adjacency[target_index].add(class_index)
        if len(set(permutation)) != len(permutation):
            raise RuntimeError(f"{generator['name']} is not a permutation")
        check_indices = tuple(
            sorted(
                {
                    0,
                    len(class_representatives) // 2,
                    len(class_representatives) - 1,
                }
            )
        )
        direct_checks = []
        for class_index in check_indices:
            tail = class_representatives[class_index]
            transformed = transform_relations(
                filtered_relation_components(minimal, slots, tail),
                generator["arrow_images"],
            )
            target_signature = truncated_ideal_signature(transformed)
            target_index = permutation[class_index]
            if target_signature != ideal_signatures[target_index]:
                raise RuntimeError(
                    f"{generator['name']} failed direct ideal check "
                    f"on class {class_index}"
                )
            direct_checks.append(
                {
                    "source_ideal_class": class_index,
                    "source_tail": tail,
                    "target_ideal_class": target_index,
                }
            )
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": serializable_images(
                    generator["arrow_images"]
                ),
                "ideal_class_action": permutation,
                "direct_ideal_checks": direct_checks,
                "seconds": time.perf_counter() - generator_started,
            }
        )
    components = connected_components(adjacency)
    structural_residuals = {
        int(row["tail"]) for row in source_orbit["residual_rows"]
    }
    orbit_rows = []
    residual_orbits = []
    residual_tail_weight = 0
    for filtered_orbit, component in enumerate(components, start=1):
        tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in equality_classes[class_index]
            )
        )
        residual_tails = tuple(
            tail for tail in tails if tail in structural_residuals
        )
        closed_tails = tuple(
            tail for tail in tails if tail not in structural_residuals
        )
        row = {
            "homogeneous_orbit": orbit,
            "filtered_orbit": filtered_orbit,
            "ideal_class_indices": list(component),
            "raw_tails": list(tails),
            "raw_tail_weight": len(tails),
            "structural_residual_raw_tails": list(residual_tails),
            "structurally_closed_raw_tails": list(closed_tails),
            "representative_tail": tails[0],
            "requires_qpa": bool(residual_tails) and not closed_tails,
        }
        orbit_rows.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)
            residual_tail_weight += len(residual_tails)

    complete = len(selected_generators) == len(generators)
    output = {
        "schema": profile.filtered_schema,
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": (
            "exact filtered-arrow action in KQ/J^7 on "
            f"{profile.short_name} homogeneous orbit {orbit}"
        ),
        "sources": {"census": source},
        "homogeneous_orbit": orbit,
        "software": {"python": platform.python_version()},
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "ideal_identity": "canonical binary ideal row space in KQ/J^7",
            "filtered_generators": (
                "a generating set for the homogeneous stabilizer and every "
                "elementary degree-3 and degree-5 arrow lift"
            ),
            "higher_lifts": (
                "degree-7 lifts first change quadratic relations in degree "
                "8 and therefore act trivially modulo J^7"
            ),
        },
        "counts": {
            "exact_target_raw_tails": len(exact_tails),
            "equal_ideal_classes": len(equality_classes),
            "homogeneous_stabilizer_order": stabilizer_order,
            "homogeneous_stabilizer_generator_count": (
                stabilizer_generator_count
            ),
            "available_action_generators": len(generators),
            "checked_action_generators": len(selected_generators),
            "filtered_isomorphism_orbits": len(components),
            "input_structural_residual_raw_tails": len(
                structural_residuals
            ),
            "residuals_closed_by_orbit_saturation": (
                len(structural_residuals) - residual_tail_weight
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "qpa_residual_raw_tail_weight": residual_tail_weight,
        },
        "equality_classes": [
            {
                "ideal_class": index,
                "raw_tails": list(tails),
                "representative_tail": tails[0],
            }
            for index, tails in enumerate(equality_classes)
        ],
        "generator_actions": action_rows,
        "filtered_orbits": orbit_rows,
        "qpa_residual_filtered_orbits": residual_orbits,
        "seconds": time.perf_counter() - started,
    }
    return output


def build_capacity(
    profile: D24MultiTailProfile,
    homogeneous: dict,
    *,
    source: str,
) -> dict:
    """Build the complete same-parity tail capacity for one profile."""

    started = time.perf_counter()
    if len(homogeneous["profiles"]) != 1:
        raise RuntimeError("expected exactly one homogeneous profile")
    source_profile = homogeneous["profiles"][0]
    if (
        source_profile["label"] != profile.label
        or tuple(
            tuple(layer) for layer in source_profile["source_layers"]
        )
        != profile.layers
        or not source_profile["completed"]
        or int(source_profile["raw_homogeneous_flag_count"])
        != profile.raw_flags
        or int(source_profile["arrow_change_orbit_count"])
        != profile.homogeneous_orbits
    ):
        raise RuntimeError("homogeneous artifact has incompatible scope")

    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")

    rows = []
    for orbit_index, source_row in enumerate(
        source_profile["orbit_representatives"],
        start=1,
    ):
        nonzero_signature = deserialize_signature(source_row["signature"])
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        orbit_size = GROUP_ORDER // len(stabilizer)
        if orbit_size * len(stabilizer) != GROUP_ORDER:
            raise RuntimeError("homogeneous orbit-stabilizer failed")

        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        dimensions = [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ]
        if dimensions != source_row["minimal_relation_dimensions"]:
            raise RuntimeError("stored minimal relation dimensions changed")
        slots = all_same_parity_tail_slots(signature, minimal)
        target_counts = collections.Counter(
            slot.target_degree for slot in slots
        )
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "raw_flag_weight": orbit_size,
                "homogeneous_stabilizer_order": len(stabilizer),
                "signature": serialize_signature(nonzero_signature),
                "minimal_relation_dimensions": dimensions,
                "full_multi_jump": {
                    "tail_slot_count": len(slots),
                    "raw_tail_assignment_count": 1 << len(slots),
                    "tail_slot_count_by_target_degree": {
                        str(degree): count
                        for degree, count in sorted(target_counts.items())
                    },
                    "row_template_count_by_target_degree": {
                        str(degree): len(
                            row_templates(minimal, slots, degree)
                        )
                        for degree in range(4, ZERO_RADICAL_DEGREE + 1)
                    },
                    "tail_slots": [asdict(slot) for slot in slots],
                },
            }
        )

    if len(rows) != profile.homogeneous_orbits:
        raise RuntimeError("homogeneous orbit count changed")
    if sum(row["raw_flag_weight"] for row in rows) != profile.raw_flags:
        raise RuntimeError("homogeneous orbit weights do not exhaust flags")
    slot_distribution = collections.Counter(
        row["full_multi_jump"]["tail_slot_count"] for row in rows
    )
    if dict(slot_distribution) != dict(profile.tail_slot_distribution):
        raise RuntimeError("complete tail-slot distribution changed")
    full_cover = sum(
        row["full_multi_jump"]["raw_tail_assignment_count"] for row in rows
    )
    if full_cover != profile.complete_cover:
        raise RuntimeError("complete multi-jump cover changed")

    return {
        "schema": profile.capacity_schema,
        "status": "verified-computationally",
        "scope": (
            "all exact homogeneous arrow-change orbits of "
            f"{profile.short_name} and every same-parity multi-jump tail"
        ),
        "label": profile.label,
        "field": "GF(2)",
        "layers": [list(layer) for layer in profile.layers],
        "source": source,
        "homogeneous": {
            "raw_flag_count": profile.raw_flags,
            "arrow_change_group_order": GROUP_ORDER,
            "orbit_count": len(rows),
            "orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        row["raw_flag_weight"] for row in rows
                    ).items()
                )
            ),
        },
        "complete_same_parity_cover_count": full_cover,
        "orbits": rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
    }


def extension_masks(indices):
    return tuple(
        sum(
            ((choice >> position) & 1) << slot_index
            for position, slot_index in enumerate(indices)
        )
        for choice in range(1 << len(indices))
    )


def expected_prefix_dimension(profile, max_degree):
    return 2 + sum(
        sum(profile.layers[degree - 1])
        for degree in range(
            1,
            min(max_degree, len(profile.layers)) + 1,
        )
    )


def build_census(
    profile: D24MultiTailProfile,
    capacity: dict,
    *,
    source: str,
    orbit_limit: int | None = None,
) -> dict:
    """Build the exact staged ideal census for a configured profile."""

    started = time.perf_counter()
    if (
        capacity["label"] != profile.label
        or capacity["homogeneous"]["raw_flag_count"] != profile.raw_flags
        or capacity["homogeneous"]["orbit_count"]
        != profile.homogeneous_orbits
        or capacity["complete_same_parity_cover_count"]
        != profile.complete_cover
    ):
        raise RuntimeError("capacity artifact has incompatible scope")
    source_orbits = capacity["orbits"]
    if orbit_limit is not None:
        if orbit_limit <= 0:
            raise ValueError("--orbit-limit must be positive")
        source_orbits = source_orbits[:orbit_limit]

    orbit_rows = []
    aggregate_categories = collections.Counter()
    aggregate_terminal_flat = 0
    aggregate_raw_tails = 0
    aggregate_residuals = 0
    for source_orbit in source_orbits:
        orbit_started = time.perf_counter()
        nonzero_signature = deserialize_signature(
            source_orbit["signature"]
        )
        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = all_same_parity_tail_slots(signature, minimal)
        recorded_full = source_orbit["full_multi_jump"]
        if (
            len(slots) != recorded_full["tail_slot_count"]
            or 1 << len(slots)
            != recorded_full["raw_tail_assignment_count"]
        ):
            raise RuntimeError("multi-jump capacity reconstruction changed")

        candidates = (0,)
        stage_rows = []
        for degree in range(4, ZERO_RADICAL_DEGREE + 1):
            stage_started = time.perf_counter()
            new_indices = tuple(
                index
                for index, slot in enumerate(slots)
                if slot.target_degree == degree
            )
            masks = extension_masks(new_indices)
            templates = row_templates(minimal, slots, degree)
            expected = expected_prefix_dimension(profile, degree)
            dimensions = collections.Counter()
            survivors = []
            for base, mask in itertools.product(candidates, masks):
                tail = base | mask
                dimension = truncated_dimension(templates, tail, degree)
                dimensions[dimension] += 1
                if dimension == expected:
                    survivors.append(tail)
                elif dimension > expected:
                    raise RuntimeError(
                        "a filtered quotient exceeded its homogeneous prefix"
                    )
            candidates = tuple(survivors)
            stage_rows.append(
                {
                    "degree": degree,
                    "new_tail_slot_indices": list(new_indices),
                    "new_tail_bit_count": len(new_indices),
                    "input_branch_count": (
                        sum(dimensions.values())
                    ),
                    "expected_prefix_dimension": expected,
                    "truncated_dimension_distribution": {
                        str(key): value
                        for key, value in sorted(dimensions.items())
                    },
                    "survivor_count": len(candidates),
                    "ideal_row_template_count": len(templates),
                    "seconds": time.perf_counter() - stage_started,
                }
            )

        categories = collections.Counter()
        category_examples = {}
        residual_rows = []
        for tail in candidates:
            category, witness = classify(minimal, slots, tail)
            categories[category] += 1
            category_examples.setdefault(category, witness)
            if category == "qpa_residual":
                residual_rows.append(
                    {
                        "tail": tail,
                        "relation_components": [
                            [list(component) for component in relation]
                            for relation in filtered_relation_components(
                                minimal,
                                slots,
                                tail,
                            )
                        ],
                    }
                )

        raw_tail_count = 1 << len(slots)
        aggregate_raw_tails += raw_tail_count
        aggregate_terminal_flat += len(candidates)
        aggregate_categories.update(categories)
        aggregate_residuals += len(residual_rows)
        orbit_rows.append(
            {
                "homogeneous_orbit": source_orbit["homogeneous_orbit"],
                "raw_flag_weight": source_orbit["raw_flag_weight"],
                "homogeneous_stabilizer_order": source_orbit[
                    "homogeneous_stabilizer_order"
                ],
                "signature": source_orbit["signature"],
                "minimal_relation_dimensions": source_orbit[
                    "minimal_relation_dimensions"
                ],
                "full_multi_jump": {
                    key: value
                    for key, value in recorded_full.items()
                    if key != "tail_slots"
                },
                "stages": stage_rows,
                "terminal_flat_tail_count": len(candidates),
                "terminal_flat_tails": list(candidates),
                "exclusive_structural_categories": dict(
                    sorted(categories.items())
                ),
                "category_examples": category_examples,
                "qpa_residual_raw_tail_count": len(residual_rows),
                "residual_rows": residual_rows,
                "seconds": time.perf_counter() - orbit_started,
            }
        )

    complete = len(source_orbits) == profile.homogeneous_orbits
    return {
        "schema": profile.census_schema,
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "outcome": (
            "exact_structural_partition_with_qpa_residuals"
            if complete and aggregate_residuals
            else (
                "exact_structural_closure"
                if complete
                else "partial_homogeneous_orbit_pilot"
            )
        ),
        "scope": (
            f"{len(source_orbits)} of {profile.homogeneous_orbits} "
            "homogeneous arrow-change orbits and every same-parity "
            "multi-jump tail"
        ),
        "label": profile.label,
        "field": "GF(2)",
        "layers": [list(layer) for layer in profile.layers],
        "source": source,
        "counts": {
            "homogeneous_orbits": len(source_orbits),
            "covered_raw_homogeneous_flags": sum(
                int(row["raw_flag_weight"]) for row in source_orbits
            ),
            "representative_raw_multi_jump_tails": aggregate_raw_tails,
            "terminal_flat_raw_tails": aggregate_terminal_flat,
            "exclusive_structural_categories": dict(
                sorted(aggregate_categories.items())
            ),
            "qpa_residual_raw_tails": aggregate_residuals,
        },
        "orbits": orbit_rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
    }


def summarize_filtered_orbits(
    profile: D24MultiTailProfile,
    actions: tuple[tuple[str, dict, float], ...],
    *,
    census_source: str,
    program_source: str,
    workers: int,
    seconds: float,
) -> dict:
    """Validate and summarize all configured filtered-action artifacts."""

    if len(actions) != profile.homogeneous_orbits:
        raise RuntimeError("filtered action set has the wrong size")
    totals = collections.Counter()
    rows = []
    for expected_orbit, (artifact, action, wall_seconds) in enumerate(
        actions,
        start=1,
    ):
        if (
            not action["complete"]
            or int(action["homogeneous_orbit"]) != expected_orbit
            or action["schema"] != profile.filtered_schema
        ):
            raise RuntimeError(
                f"filtered orbit {expected_orbit} is incomplete"
            )
        counts = action["counts"]
        totals.update(
            {
                key: int(counts[key])
                for key in (
                    "exact_target_raw_tails",
                    "equal_ideal_classes",
                    "filtered_isomorphism_orbits",
                    "input_structural_residual_raw_tails",
                    "residuals_closed_by_orbit_saturation",
                    "qpa_residual_filtered_orbits",
                    "qpa_residual_raw_tail_weight",
                )
            }
        )
        rows.append(
            {
                "homogeneous_orbit": expected_orbit,
                "artifact": artifact,
                "counts": counts,
                "program_seconds": action["seconds"],
                "worker_wall_seconds": wall_seconds,
            }
        )
    return {
        "schema": profile.filtered_summary_schema,
        "status": "verified-computationally",
        "complete": True,
        "scope": (
            f"all {profile.homogeneous_orbits} {profile.short_name} "
            "homogeneous arrow-change orbits"
        ),
        "sources": {
            "census": census_source,
            "program": program_source,
        },
        "software": {"python": platform.python_version()},
        "workers": workers,
        "counts": dict(totals),
        "rows": rows,
        "seconds": seconds,
    }
