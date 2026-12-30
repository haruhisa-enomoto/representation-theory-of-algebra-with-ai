"""Exact neutral reconstruction of compact binary rank-two presentation covers.

This module audits the bound-independent combinatorial part of presentation
schema v19.  It deliberately does not import :mod:`cartan_campaign.runner`:
runner-side code remains responsible for validating the QPA and theory
certificates carried by the sparse post-screen rows.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
from typing import Callable, Literal

from lib.cartan_rank_two.commutators import (
    gf2_bipartite_affine_ideal_hh0_screen,
    gf2_bipartite_affine_ideal_hh0_universal_certificate,
)
from lib.cartan_rank_two.filtered import (
    gf2_component_quadratic_top_socle_certificate,
    gf2_component_relation_socle_recurrence_from_exact_ideal,
)
from lib.cartan_rank_two.filtered_family import (
    gf2_complete_linear_family_relation_socle_certificate,
    gf2_filtered_family_relation_socle_certificate,
)
from lib.cartan_rank_two.filtered_tail_action import (
    FilteredIdealClassSpace,
    filtered_ideal_action_components,
    filtered_ideal_class_space,
    gf2_filtered_arrow_action_generators,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    filtered_ideal_row_templates,
    gf2_same_parity_tail_slot_count,
    gf2_same_parity_tail_slots,
    gf2_single_jump_gauge_transitivity_certificate,
    stagewise_flat_tail_census,
)
from lib.cartan_rank_two.flag_orbits import (
    GF2BipartiteFlagOrbit,
    gf2_bipartite_arrow_change_order,
    gf2_generated_bipartite_group_order,
    gf2_transform_bipartite_signature,
)
from lib.cartan_rank_two.flags import (
    bipartite_words,
    deserialize_bipartite_signature,
    gf2_minimal_bipartite_relation_layers,
    gf2_universal_bipartite_next,
    serialize_bipartite_signature,
)
from lib.cartan_rank_two.gf2 import (
    gf2_canonical_basis,
    gf2_standard_basis,
)
from lib.cartan_rank_two.gradings import (
    gf2_component_positive_grading_certificate,
)
from lib.cartan_rank_two.qpa import (
    GF2MultiFilteredRelationEncoder,
    gf2_multi_filtered_relation_components,
    gf2_prepare_multi_filtered_relation_encoder,
)
from lib.cartan_rank_two.relation_capacity import (
    rank_two_partial_relation_valuation_capacity_certificate,
)

from .automatic_recurrence import automatic_gf2_line_omega2_recurrence
from .census import RankTwoProfile
from .known import certified_presentation_orbit_closure
from .models import PRESENTATION_SCHEMA
from .presentations import (
    REPRESENTATIVE_SCREEN_PILOT_POLICY,
    _finish_pre_qpa_screen_cover,
    _new_pre_qpa_screen_cover,
    _pilot_prefers_relation_first,
    _record_pre_qpa_screen_closure,
    _representative_screen_pilot_indices,
    _run_ordered_representative_screens,
    _filtered_family_relation_socle_closure,
    _universal_zeroth_hochschild_homology_closure,
    _zeroth_hochschild_homology_closure,
)


CanonicalRelationComponent = tuple[int, int, int]
CanonicalRelation = tuple[CanonicalRelationComponent, ...]
CanonicalRelations = tuple[CanonicalRelation, ...]
CompactOrbitKind = Literal[
    "pre-tail-closure",
    "certified-syzygy-recurrence-closure",
    "universal-hh0-closure",
    "filtered-family-relation-socle-closure",
    "single-jump-gauge-closure",
    "empty-flat-cover",
    "evaluated-hh0-closure",
    "filtered-cover",
]
CompactProgressCallback = Callable[[dict[str, object]], None]
CompactOrbitAuditLoader = Callable[[int], "CompactOrbitAudit | None"]
CompactOrbitAuditSaver = Callable[["CompactOrbitAudit"], None]

_PRE_QPA_CLOSURES = (
    "positive-grading",
    "quadratic-top-socle",
    "minimal-relation-simple-summand",
)
_POST_SCREEN_OUTCOMES = (
    "minimal-relation-simple-summand",
    "positive-grading-reduced-groebner",
    "saorin-guard-reduced-groebner",
    "syzygy-recurrence-qpa",
    "qpa-bounded-resolution",
)


@dataclass(frozen=True)
class CompactResidualIdentity:
    """One reconstructed residual representative and its sparse row identity."""

    homogeneous_orbit: int
    filtered_class: int
    representative_tail: int
    representative_equal_ideal_class: int
    covered_equal_ideal_classes: tuple[int, ...]
    covered_flat_tail_assignments: int
    relations: CanonicalRelations
    post_screen_position: int
    outcome: str


@dataclass(frozen=True)
class CompactOrbitAudit:
    """Exact reconstruction totals for one terminal homogeneous orbit."""

    homogeneous_orbit: int
    kind: CompactOrbitKind
    raw_weight: int
    stabilizer_order: int
    flat_tail_assignments: int
    equal_ideal_classes: int
    filtered_isomorphism_classes: int
    filtered_action_steps: int
    relation_capacity_closed_raw_tail_assignments: int
    certified_syzygy_recurrence_covered_raw_tail_assignments: int
    certified_syzygy_recurrence_rejected_nonflat_tail_assignments: int
    certified_syzygy_recurrence_closed_flat_tail_assignments: int
    gauge_closed_flat_tail_assignments: int
    gauge_rejected_nonflat_tail_assignments: int
    hh0_universal_closed_raw_tail_assignments: int
    hh0_closed_flat_tail_assignments: int
    filtered_family_relation_socle_closed_raw_tail_assignments: int
    pre_qpa_closure_counts: tuple[tuple[str, int], ...]
    post_screen_outcome_counts: tuple[tuple[str, int], ...]
    residuals: tuple[CompactResidualIdentity, ...]

    def pre_qpa_count(self, closure: str) -> int:
        """Return the reconstructed count for one pre-QPA closure."""

        return dict(self.pre_qpa_closure_counts).get(closure, 0)

    def post_screen_count(self, outcome: str) -> int:
        """Return the reconstructed count for one sparse outcome."""

        return dict(self.post_screen_outcome_counts).get(outcome, 0)


@dataclass(frozen=True)
class CompactPresentationAudit:
    """Exact orbit-by-orbit audit of one complete schema-v19 cover."""

    profile: str
    orbits: tuple[CompactOrbitAudit, ...]
    residuals: tuple[CompactResidualIdentity, ...]


def compact_orbit_audit_from_dict(value: object) -> CompactOrbitAudit:
    """Reconstruct one strictly typed orbit audit from a JSON object."""

    if not isinstance(value, dict):
        _fail("a cached compact orbit audit must be an object")

    def count_pairs(key: str) -> tuple[tuple[str, int], ...]:
        rows = value.get(key)
        if not isinstance(rows, (list, tuple)):
            _fail(f"cached {key} must be a sequence")
        answer = []
        for row in rows:
            if (
                not isinstance(row, (list, tuple))
                or len(row) != 2
                or not isinstance(row[0], str)
            ):
                _fail(f"cached {key} has a malformed row")
            answer.append(
                (
                    row[0],
                    _checked_nonnegative_int(
                        row[1],
                        label=f"cached {key} count",
                    ),
                )
            )
        return tuple(answer)

    raw_residuals = value.get("residuals")
    if not isinstance(raw_residuals, (list, tuple)):
        _fail("cached compact residuals must be a sequence")
    residuals = []
    for raw in raw_residuals:
        if not isinstance(raw, dict):
            _fail("a cached compact residual must be an object")
        covered = raw.get("covered_equal_ideal_classes")
        if not isinstance(covered, (list, tuple)):
            _fail("cached covered equal-ideal classes must be a sequence")
        residuals.append(
            CompactResidualIdentity(
                homogeneous_orbit=_checked_positive_int(
                    raw.get("homogeneous_orbit"),
                    label="cached residual homogeneous orbit",
                ),
                filtered_class=_checked_positive_int(
                    raw.get("filtered_class"),
                    label="cached residual filtered class",
                ),
                representative_tail=_checked_nonnegative_int(
                    raw.get("representative_tail"),
                    label="cached residual representative tail",
                ),
                representative_equal_ideal_class=_checked_positive_int(
                    raw.get("representative_equal_ideal_class"),
                    label="cached residual equal-ideal representative",
                ),
                covered_equal_ideal_classes=tuple(
                    _checked_positive_int(
                        item,
                        label="cached covered equal-ideal class",
                    )
                    for item in covered
                ),
                covered_flat_tail_assignments=_checked_positive_int(
                    raw.get("covered_flat_tail_assignments"),
                    label="cached covered flat-tail assignments",
                ),
                relations=_canonical_relations(raw.get("relations")),
                post_screen_position=_checked_nonnegative_int(
                    raw.get("post_screen_position"),
                    label="cached post-screen position",
                ),
                outcome=(
                    raw["outcome"]
                    if isinstance(raw.get("outcome"), str)
                    else _fail("cached residual outcome must be a string")
                ),
            )
        )
    kind = value.get("kind")
    if kind not in {
        "pre-tail-closure",
        "certified-syzygy-recurrence-closure",
        "universal-hh0-closure",
        "filtered-family-relation-socle-closure",
        "single-jump-gauge-closure",
        "empty-flat-cover",
        "evaluated-hh0-closure",
        "filtered-cover",
    }:
        _fail("cached compact orbit kind is unknown")
    integer_fields = (
        "homogeneous_orbit",
        "raw_weight",
        "stabilizer_order",
        "flat_tail_assignments",
        "equal_ideal_classes",
        "filtered_isomorphism_classes",
        "filtered_action_steps",
        "relation_capacity_closed_raw_tail_assignments",
        "certified_syzygy_recurrence_covered_raw_tail_assignments",
        "certified_syzygy_recurrence_rejected_nonflat_tail_assignments",
        "certified_syzygy_recurrence_closed_flat_tail_assignments",
        "gauge_closed_flat_tail_assignments",
        "gauge_rejected_nonflat_tail_assignments",
        "hh0_universal_closed_raw_tail_assignments",
        "hh0_closed_flat_tail_assignments",
        "filtered_family_relation_socle_closed_raw_tail_assignments",
    )
    checked = {
        field: _checked_nonnegative_int(
            value.get(field),
            label=f"cached {field}",
        )
        for field in integer_fields
    }
    if checked["homogeneous_orbit"] == 0:
        _fail("cached homogeneous orbit must be positive")
    if checked["raw_weight"] == 0 or checked["stabilizer_order"] == 0:
        _fail("cached orbit weight and stabilizer order must be positive")
    return CompactOrbitAudit(
        **checked,
        kind=kind,
        pre_qpa_closure_counts=count_pairs("pre_qpa_closure_counts"),
        post_screen_outcome_counts=count_pairs("post_screen_outcome_counts"),
        residuals=tuple(residuals),
    )


@dataclass(frozen=True)
class _PreQPAResidual:
    filtered_class: int
    representative_tail: int
    representative_equal_ideal_class: int
    covered_equal_ideal_classes: tuple[int, ...]
    covered_flat_tail_assignments: int
    relations: CanonicalRelations


def _fail(message: str) -> None:
    raise ValueError(message)


def _checked_nonnegative_int(value: object, *, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        _fail(f"{label} must be a nonnegative integer")
    return value


def _checked_positive_int(value: object, *, label: str) -> int:
    result = _checked_nonnegative_int(value, label=label)
    if result == 0:
        _fail(f"{label} must be positive")
    return result


def _canonical_relations(value: object) -> CanonicalRelations:
    if not isinstance(value, (list, tuple)):
        _fail("relations must be a sequence")
    relations = []
    for relation in value:
        if not isinstance(relation, (list, tuple)) or not relation:
            _fail("each relation must be a nonempty sequence")
        components = []
        for component in relation:
            if not isinstance(component, (list, tuple)) or len(component) != 3:
                _fail("each relation component must have three entries")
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
            ):
                _fail("a relation component is malformed")
            components.append((start, degree, bits))
        relations.append(tuple(components))
    return tuple(relations)


def _deserialize_stabilizer_generators(
    serialized: object,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    if not isinstance(serialized, list):
        _fail("homogeneous stabilizer generators must be a list")
    generators = []
    for element in serialized:
        if not isinstance(element, list) or len(element) != 2:
            _fail("a homogeneous stabilizer generator needs two blocks")
        blocks = []
        for block in element:
            if (
                not isinstance(block, list)
                or not block
                or any(
                    not isinstance(value, int) or isinstance(value, bool) or value < 0
                    for value in block
                )
            ):
                _fail("a homogeneous stabilizer block is malformed")
            blocks.append(tuple(block))
        generators.append((blocks[0], blocks[1]))
    if len(set(generators)) != len(generators):
        _fail("homogeneous stabilizer generators are duplicated")
    return tuple(generators)


def _validate_signature(
    signature: object,
    profile: RankTwoProfile,
) -> None:
    expected_dimensions = (*profile.layers, (0, 0))
    if not isinstance(signature, tuple) or len(signature) != len(expected_dimensions):
        _fail("the homogeneous signature has the wrong depth")
    for degree, (layer, dimensions) in enumerate(
        zip(signature, expected_dimensions, strict=True),
        start=1,
    ):
        if not isinstance(layer, tuple) or len(layer) != 2:
            _fail("a homogeneous signature layer is malformed")
        for start in (0, 1):
            basis = layer[start]
            if len(basis) != dimensions[start]:
                _fail("a homogeneous signature basis has the wrong rank")
            ambient = len(bipartite_words(profile.arrows, start, degree))
            if any(vector >= 1 << ambient for vector in basis):
                _fail("a homogeneous signature basis leaves its path space")
        if degree == 1:
            if any(
                layer[start] != gf2_standard_basis(profile.arrows[start])
                for start in (0, 1)
            ):
                _fail("the degree-one signature does not match the arrows")
            continue
        if any(gf2_canonical_basis(layer[start]) != layer[start] for start in (0, 1)):
            _fail("a homogeneous signature basis is not canonical")
        universal = gf2_universal_bipartite_next(
            signature[degree - 2],
            profile.arrows,
            degree - 1,
        )
        if any(
            gf2_canonical_basis((*universal[start], *layer[start]))
            != gf2_canonical_basis(universal[start])
            for start in (0, 1)
        ):
            _fail("the homogeneous signature is not a quotient-dual flag")


def _reconstruct_flag_orbit(
    row: dict[str, object],
    profile: RankTwoProfile,
) -> GF2BipartiteFlagOrbit:
    serialized_signature = row.get("homogeneous_signature")
    try:
        signature = deserialize_bipartite_signature(serialized_signature)
    except (TypeError, ValueError) as error:
        raise ValueError("the homogeneous signature is malformed") from error
    _validate_signature(signature, profile)
    if serialize_bipartite_signature(signature) != serialized_signature:
        _fail("the homogeneous signature is not canonically serialized")

    raw_weight = _checked_positive_int(
        row.get("raw_weight"),
        label="homogeneous raw weight",
    )
    stabilizer_order = _checked_positive_int(
        row.get("stabilizer_order"),
        label="homogeneous stabilizer order",
    )
    generators = _deserialize_stabilizer_generators(
        row.get("homogeneous_stabilizer_generators")
    )
    try:
        generated_order = gf2_generated_bipartite_group_order(
            generators,
            profile.arrows,
        )
        fixes_signature = all(
            gf2_transform_bipartite_signature(signature, generator) == signature
            for generator in generators
        )
        group_order = gf2_bipartite_arrow_change_order(profile.arrows)
    except (RuntimeError, TypeError, ValueError) as error:
        raise ValueError("the homogeneous stabilizer is malformed") from error
    if (
        generated_order != stabilizer_order
        or not fixes_signature
        or raw_weight * stabilizer_order != group_order
    ):
        _fail("the homogeneous orbit-stabilizer data is inconsistent")
    return GF2BipartiteFlagOrbit(
        signature=signature,
        raw_weight=raw_weight,
        stabilizer_order=stabilizer_order,
        stabilizer_generators=generators,
    )


def _empty_pre_qpa_cover() -> dict[str, object]:
    cover = _new_pre_qpa_screen_cover(
        representative_count=0,
        scheduler=None,
    )
    _finish_pre_qpa_screen_cover(
        cover,
        residual_representatives=0,
        residual_equal_ideal_classes=0,
        residual_flat_tail_assignments=0,
        equal_ideal_classes=0,
        flat_tail_assignments=0,
    )
    return cover


def _gauge_pre_qpa_cover(flat_tail_count: int) -> dict[str, object]:
    cover = _new_pre_qpa_screen_cover(
        representative_count=1,
        scheduler={
            "policy": "single-jump-gauge-transitivity-v1",
            "order": "positive-grading-only",
            "representative_count": 1,
        },
    )
    _record_pre_qpa_screen_closure(
        cover,
        closure="positive-grading",
        equal_ideal_classes=0,
        flat_tail_assignments=flat_tail_count,
    )
    _finish_pre_qpa_screen_cover(
        cover,
        residual_representatives=0,
        residual_equal_ideal_classes=0,
        residual_flat_tail_assignments=0,
        equal_ideal_classes=0,
        flat_tail_assignments=flat_tail_count,
    )
    return cover


def _reconstruct_pre_qpa_cover(
    *,
    space: FilteredIdealClassSpace,
    components: tuple[tuple[int, ...], ...],
    encoder: GF2MultiFilteredRelationEncoder,
    arrows: tuple[int, int],
    loewy_length: int,
    orbit_index: int,
    on_progress: CompactProgressCallback | None,
) -> tuple[dict[str, object], tuple[_PreQPAResidual, ...]]:
    """Replay the exact defining-section screens without retaining closures."""

    cover = _new_pre_qpa_screen_cover(
        representative_count=len(components),
        scheduler=None,
    )
    tail_to_class = {
        tail: class_index
        for class_index, tails in enumerate(space.equality_classes)
        for tail in tails
    }
    records: dict[int, dict[str, object]] = {}
    grading_or_quadratic_attempts = 0
    relation_socle_attempts = 0

    def representative_record(index: int) -> dict[str, object]:
        cached = records.get(index)
        if cached is not None:
            return cached
        component = components[index]
        covered_tails = tuple(
            tail
            for class_index in component
            for tail in space.equality_classes[class_index]
        )
        if not covered_tails:
            _fail("a filtered-action component covers no flat tail")
        representative_tail = min(covered_tails)
        representative_class = tail_to_class[representative_tail]
        record: dict[str, object] = {
            "filtered_class": index + 1,
            "component": component,
            "covered_tails": covered_tails,
            "representative_tail": representative_tail,
            "representative_class": representative_class,
            "relations": encoder.relations_at(representative_tail),
        }
        records[index] = record
        return record

    def run_grading_and_quadratic(record: dict[str, object]) -> None:
        nonlocal grading_or_quadratic_attempts
        if "grading" in record:
            return
        grading_or_quadratic_attempts += 1
        relations = record["relations"]
        grading = gf2_component_positive_grading_certificate(
            relations,
            arrows,
        )
        record["grading"] = grading
        if grading is not None:
            record["quadratic_top_socle"] = None
            record["grading_or_quadratic_closes"] = True
            return
        quadratic = gf2_component_quadratic_top_socle_certificate(
            relations,
            arrows,
        )
        record["quadratic_top_socle"] = quadratic
        record["grading_or_quadratic_closes"] = quadratic.has_recurrence

    def run_relation_socle(record: dict[str, object]) -> None:
        nonlocal relation_socle_attempts
        if "relation_socle" in record:
            return
        relation_socle_attempts += 1
        representative_class = int(record["representative_class"])
        relation_socle = gf2_component_relation_socle_recurrence_from_exact_ideal(
            record["relations"],
            arrows,
            loewy_length=loewy_length,
            truncated_ideal_basis=space.ideal_signatures[representative_class],
            truncated_ideal_annihilator=space.annihilator_signatures[
                representative_class
            ],
            search_phase="defining-relation-section",
        )
        record["relation_socle"] = relation_socle
        record["relation_socle_closes"] = relation_socle.closes_prescribed_profile

    pilot_indices = _representative_screen_pilot_indices(len(components))
    for index in pilot_indices:
        record = representative_record(index)
        run_grading_and_quadratic(record)
        run_relation_socle(record)
    pilot_grading_closures = sum(
        bool(records[index]["grading_or_quadratic_closes"]) for index in pilot_indices
    )
    pilot_relation_closures = sum(
        bool(records[index]["relation_socle_closes"]) for index in pilot_indices
    )
    relation_first = _pilot_prefers_relation_first(
        pilot_size=len(pilot_indices),
        grading_or_quadratic_closures=pilot_grading_closures,
        relation_socle_closures=pilot_relation_closures,
    )
    scheduler = {
        "policy": REPRESENTATIVE_SCREEN_PILOT_POLICY,
        "order": (
            "relation-socle-then-grading-quadratic"
            if relation_first
            else "grading-quadratic-then-relation-socle"
        ),
        "representative_count": len(components),
        "pilot_representative_ordinals": [index + 1 for index in pilot_indices],
        "pilot_grading_or_quadratic_closures": (pilot_grading_closures),
        "pilot_relation_socle_closures": pilot_relation_closures,
    }

    residuals = []
    progress_stride = max(1, len(components) // 500)
    if on_progress is not None and components:
        on_progress(
            {
                "kind": "stage",
                "stage": "compact-cover-replay",
                "current": 0,
                "total": len(components),
                "detail": f"orbit {orbit_index}: exact representative screens",
            }
        )
    for index in range(len(components)):
        record = representative_record(index)
        selected = _run_ordered_representative_screens(
            record,
            relation_first=relation_first,
            run_grading_and_quadratic=run_grading_and_quadratic,
            run_relation_socle=run_relation_socle,
        )
        component = tuple(record["component"])
        covered_tails = tuple(record["covered_tails"])
        if selected == "grading-quadratic":
            closure = (
                "positive-grading"
                if record.get("grading") is not None
                else "quadratic-top-socle"
            )
            _record_pre_qpa_screen_closure(
                cover,
                closure=closure,
                equal_ideal_classes=len(component),
                flat_tail_assignments=len(covered_tails),
            )
        elif selected == "relation-socle":
            _record_pre_qpa_screen_closure(
                cover,
                closure="minimal-relation-simple-summand",
                equal_ideal_classes=len(component),
                flat_tail_assignments=len(covered_tails),
            )
        else:
            residuals.append(
                _PreQPAResidual(
                    filtered_class=int(record["filtered_class"]),
                    representative_tail=int(record["representative_tail"]),
                    representative_equal_ideal_class=int(
                        record["representative_class"]
                    ),
                    covered_equal_ideal_classes=component,
                    covered_flat_tail_assignments=len(covered_tails),
                    relations=_canonical_relations(record["relations"]),
                )
            )
        records.pop(index, None)
        completed = index + 1
        if on_progress is not None and (
            completed == len(components) or completed % progress_stride == 0
        ):
            on_progress(
                {
                    "kind": "stage",
                    "stage": "compact-cover-replay",
                    "current": completed,
                    "total": len(components),
                    "detail": (f"orbit {orbit_index}: exact representative screens"),
                }
            )

    scheduler["grading_or_quadratic_attempts"] = grading_or_quadratic_attempts
    scheduler["relation_socle_attempts"] = relation_socle_attempts
    cover["scheduler"] = scheduler
    _finish_pre_qpa_screen_cover(
        cover,
        residual_representatives=len(residuals),
        residual_equal_ideal_classes=sum(
            len(residual.covered_equal_ideal_classes) for residual in residuals
        ),
        residual_flat_tail_assignments=sum(
            residual.covered_flat_tail_assignments for residual in residuals
        ),
        equal_ideal_classes=space.class_count,
        flat_tail_assignments=sum(len(tails) for tails in space.equality_classes),
    )
    return cover, tuple(residuals)


def _validate_post_screen_rows(
    row: dict[str, object],
    *,
    orbit_index: int,
    residuals: tuple[_PreQPAResidual, ...],
) -> tuple[
    tuple[CompactResidualIdentity, ...],
    tuple[tuple[str, int], ...],
]:
    rows = row.get("post_screen_rows")
    if not isinstance(rows, list):
        _fail("compact post-screen rows must be a list")
    if len(rows) != len(residuals):
        _fail("compact post-screen rows do not cover every residual")

    identities = []
    outcome_counts: Counter[str] = Counter()
    for position, (recorded, residual) in enumerate(
        zip(rows, residuals, strict=True),
        start=1,
    ):
        if not isinstance(recorded, dict):
            _fail("a compact post-screen row is malformed")
        outcome = recorded.get("outcome")
        if outcome not in _POST_SCREEN_OUTCOMES:
            _fail("a compact post-screen outcome is unknown")
        if (
            recorded.get("homogeneous_orbit") != orbit_index
            or recorded.get("filtered_class") != residual.filtered_class
            or recorded.get("representative_tail") != residual.representative_tail
            or recorded.get("representative_equal_ideal_class")
            != residual.representative_equal_ideal_class
            or recorded.get("covered_equal_ideal_classes")
            != list(residual.covered_equal_ideal_classes)
            or recorded.get("covered_flat_tail_assignments")
            != residual.covered_flat_tail_assignments
            or _canonical_relations(recorded.get("relations")) != residual.relations
        ):
            _fail("a compact post-screen row changed its residual identity")

        if outcome == "minimal-relation-simple-summand":
            if (
                recorded.get("outcome_kind") != "deferred-relation-socle"
                or recorded.get("closure") != outcome
                or not isinstance(
                    recorded.get("minimal_relation_socle_certificate"),
                    dict,
                )
                or any(
                    key in recorded
                    for key in (
                        "qpa_grading_verification",
                        "qpa_syzygy_recurrence_verification",
                        "verification",
                    )
                )
            ):
                _fail("a deferred relation-socle row is malformed")
        elif outcome in {
            "positive-grading-reduced-groebner",
            "saorin-guard-reduced-groebner",
        }:
            verification = recorded.get("qpa_grading_verification")
            expected_kind = {
                "positive-grading-reduced-groebner": ("qpa-positive-grading"),
                "saorin-guard-reduced-groebner": "qpa-saorin",
            }[str(outcome)]
            expected_decision = {
                "positive-grading-reduced-groebner": "positive_grading",
                "saorin-guard-reduced-groebner": "saorin_guard",
            }[str(outcome)]
            if (
                recorded.get("outcome_kind") != expected_kind
                or recorded.get("closure") != outcome
                or not isinstance(verification, dict)
                or verification.get("decision") != expected_decision
                or any(
                    key in recorded
                    for key in (
                        "minimal_relation_socle_certificate",
                        "qpa_syzygy_recurrence_verification",
                        "verification",
                    )
                )
            ):
                _fail("a QPA grading row is malformed")
            _validate_verification_relations(
                verification,
                residual.relations,
            )
        elif outcome == "syzygy-recurrence-qpa":
            verification = recorded.get("qpa_syzygy_recurrence_verification")
            if (
                recorded.get("outcome_kind") != "qpa-syzygy-recurrence"
                or recorded.get("closure") != outcome
                or not isinstance(verification, dict)
                or verification.get("decision") != "syzygy_recurrence"
                or any(
                    key in recorded
                    for key in (
                        "minimal_relation_socle_certificate",
                        "qpa_grading_verification",
                        "verification",
                    )
                )
            ):
                _fail("a QPA syzygy-recurrence row is malformed")
            _validate_verification_relations(
                verification,
                residual.relations,
            )
        else:
            verification = recorded.get("verification")
            passes_candidate_checks = (
                verification.get("passes_candidate_checks")
                if isinstance(verification, dict)
                else None
            )
            expected_kind = (
                "candidate" if passes_candidate_checks is True else "qpa-over-bound"
            )
            if (
                "closure" in recorded
                or not isinstance(verification, dict)
                or not isinstance(passes_candidate_checks, bool)
                or recorded.get("outcome_kind") != expected_kind
                or any(
                    key in recorded
                    for key in (
                        "minimal_relation_socle_certificate",
                        "qpa_grading_verification",
                        "qpa_syzygy_recurrence_verification",
                    )
                )
            ):
                _fail("a QPA bounded-resolution row is malformed")
            _validate_verification_relations(
                verification,
                residual.relations,
            )

        outcome_counts[str(outcome)] += 1
        identities.append(
            CompactResidualIdentity(
                homogeneous_orbit=orbit_index,
                filtered_class=residual.filtered_class,
                representative_tail=residual.representative_tail,
                representative_equal_ideal_class=(
                    residual.representative_equal_ideal_class
                ),
                covered_equal_ideal_classes=(residual.covered_equal_ideal_classes),
                covered_flat_tail_assignments=(residual.covered_flat_tail_assignments),
                relations=residual.relations,
                post_screen_position=position,
                outcome=str(outcome),
            )
        )
    return tuple(identities), tuple(sorted(outcome_counts.items()))


def _validate_verification_relations(
    verification: dict[str, object],
    expected: CanonicalRelations,
) -> None:
    presentation = verification.get("presentation")
    if (
        not isinstance(presentation, dict)
        or _canonical_relations(presentation.get("relations")) != expected
    ):
        _fail("a QPA verification changed the reconstructed relations")


def _common_audit(
    *,
    row: dict[str, object],
    orbit: GF2BipartiteFlagOrbit,
    profile: RankTwoProfile,
) -> tuple[object, list[list[int]]]:
    try:
        minimal = gf2_minimal_bipartite_relation_layers(
            orbit.signature,
            profile.arrows,
        )
    except (RuntimeError, TypeError, ValueError) as error:
        raise ValueError("minimal relation reconstruction failed") from error
    relation_counts = [[len(layer[0]), len(layer[1])] for layer in minimal]
    if row.get("minimal_relation_counts") != relation_counts:
        _fail("the compact minimal-relation counts changed")
    return minimal, relation_counts


def _closure_counts(
    cover: dict[str, object],
) -> tuple[tuple[str, int], ...]:
    closures = cover.get("closures")
    if not isinstance(closures, dict) or set(closures) != set(_PRE_QPA_CLOSURES):
        _fail("the compact pre-QPA closure partition is malformed")
    counts = []
    for closure in _PRE_QPA_CLOSURES:
        values = closures.get(closure)
        if not isinstance(values, dict):
            _fail("a compact pre-QPA closure counter is malformed")
        counts.append(
            (
                closure,
                _checked_nonnegative_int(
                    values.get("representatives"),
                    label=f"{closure} representative count",
                ),
            )
        )
    return tuple(counts)


def _base_orbit_audit(
    *,
    orbit: GF2BipartiteFlagOrbit,
    orbit_index: int,
    kind: CompactOrbitKind,
    pre_qpa_cover: dict[str, object],
    post_outcomes: tuple[tuple[str, int], ...] = (),
    residuals: tuple[CompactResidualIdentity, ...] = (),
    flat_tails: int = 0,
    equal_classes: int = 0,
    filtered_classes: int = 0,
    action_steps: int = 0,
    relation_capacity_raw_tails: int = 0,
    certified_recurrence_raw_tails: int = 0,
    certified_recurrence_nonflat_tails: int = 0,
    certified_recurrence_flat_tails: int = 0,
    gauge_flat_tails: int = 0,
    gauge_nonflat_tails: int = 0,
    hh0_universal_raw_tails: int = 0,
    hh0_closed_flat_tails: int = 0,
    filtered_family_relation_socle_raw_tails: int = 0,
) -> CompactOrbitAudit:
    return CompactOrbitAudit(
        homogeneous_orbit=orbit_index,
        kind=kind,
        raw_weight=orbit.raw_weight,
        stabilizer_order=orbit.stabilizer_order,
        flat_tail_assignments=flat_tails,
        equal_ideal_classes=equal_classes,
        filtered_isomorphism_classes=filtered_classes,
        filtered_action_steps=action_steps,
        relation_capacity_closed_raw_tail_assignments=(relation_capacity_raw_tails),
        certified_syzygy_recurrence_covered_raw_tail_assignments=(
            certified_recurrence_raw_tails
        ),
        certified_syzygy_recurrence_rejected_nonflat_tail_assignments=(
            certified_recurrence_nonflat_tails
        ),
        certified_syzygy_recurrence_closed_flat_tail_assignments=(
            certified_recurrence_flat_tails
        ),
        gauge_closed_flat_tail_assignments=gauge_flat_tails,
        gauge_rejected_nonflat_tail_assignments=gauge_nonflat_tails,
        hh0_universal_closed_raw_tail_assignments=(hh0_universal_raw_tails),
        hh0_closed_flat_tail_assignments=hh0_closed_flat_tails,
        filtered_family_relation_socle_closed_raw_tail_assignments=(
            filtered_family_relation_socle_raw_tails
        ),
        pre_qpa_closure_counts=_closure_counts(pre_qpa_cover),
        post_screen_outcome_counts=post_outcomes,
        residuals=residuals,
    )


def audit_compact_presentation_orbit(
    row: object,
    profile: RankTwoProfile,
    *,
    on_progress: CompactProgressCallback | None = None,
) -> CompactOrbitAudit:
    """Reconstruct and audit one terminal schema-v19 orbit.

    The returned residual identities bind the compact quotient cover to its
    sparse rows.  Their mathematical QPA/theory certificates are intentionally
    left for runner-side validators.
    """

    if not isinstance(row, dict):
        _fail("a compact presentation orbit must be an object")
    if any(legacy in row for legacy in ("filtered_classes", "theory_rows", "qpa_rows")):
        _fail("a compact orbit retains a legacy expanded row list")
    orbit_index = _checked_positive_int(
        row.get("homogeneous_orbit"),
        label="homogeneous orbit index",
    )
    try:
        orbit = _reconstruct_flag_orbit(row, profile)
        minimal, _relation_counts = _common_audit(
            row=row,
            orbit=orbit,
            profile=profile,
        )
        recorded_cover = row.get("pre_qpa_screen_cover")
        if not isinstance(recorded_cover, dict):
            _fail("a compact orbit has no pre-QPA screen cover")

        pre_tail = row.get("pre_tail_closure")
        if pre_tail is not None:
            if not isinstance(pre_tail, dict):
                _fail("the compact pre-tail closure is malformed")
            slot_count = gf2_same_parity_tail_slot_count(
                orbit.signature,
                minimal,
            )
            raw_tail_count = 1 << slot_count
            relation_counts = tuple((len(layer[0]), len(layer[1])) for layer in minimal)
            certified_recurrence = certified_presentation_orbit_closure(
                field="GF(2)",
                dimension=profile.dimension,
                cartan=profile.cartan,
                arrows=profile.arrows,
                layers=profile.layers,
                homogeneous_signature=orbit.signature,
                minimal_relation_counts=relation_counts,
                tail_slot_count=slot_count,
            )
            if certified_recurrence is None:
                certified_recurrence = automatic_gf2_line_omega2_recurrence(
                    dimension=profile.dimension,
                    arrows=profile.arrows,
                    quotient_layers=(*profile.layers, (0, 0)),
                    homogeneous_signature=orbit.signature,
                    minimal_relations=minimal,
                    slots=gf2_same_parity_tail_slots(
                        orbit.signature,
                        minimal,
                        profile.arrows,
                    ),
                ).closure
            expected_cover = _empty_pre_qpa_cover()
            if certified_recurrence is not None:
                conflicting_fields = (
                    "tail_census",
                    "zeroth_hochschild_homology_closure",
                    "filtered_family_relation_socle_closure",
                    "single_jump_gauge_transitivity_closure",
                )
                if (
                    pre_tail != certified_recurrence
                    or row.get("tail_slot_count") != slot_count
                    or row.get("filtered_action_steps") != 0
                    or row.get("flat_tail_assignments") != 0
                    or row.get("equal_ideal_classes") != 0
                    or row.get("filtered_isomorphism_classes") != 0
                    or any(field in row for field in conflicting_fields)
                    or recorded_cover != expected_cover
                ):
                    _fail("the compact certified recurrence closure changed")
                _validate_post_screen_rows(
                    row,
                    orbit_index=orbit_index,
                    residuals=(),
                )
                return _base_orbit_audit(
                    orbit=orbit,
                    orbit_index=orbit_index,
                    kind="certified-syzygy-recurrence-closure",
                    pre_qpa_cover=expected_cover,
                    certified_recurrence_raw_tails=raw_tail_count,
                    certified_recurrence_nonflat_tails=int(
                        certified_recurrence["rejected_nonflat_tail_assignments"]
                    ),
                    certified_recurrence_flat_tails=int(
                        certified_recurrence["closed_flat_tail_assignments"]
                    ),
                )
            certified_relation_counts = relation_counts[:2]
            certificate = rank_two_partial_relation_valuation_capacity_certificate(
                profile.layers,
                certified_relation_counts,
            )
            expected = {
                "closure": "relation-valuation-forced-simple-summand",
                "evidence": [
                    "cartan-determinant-counterexample:42",
                    "cartan-determinant-counterexample:43",
                ],
                "conclusion": ("profile-mismatch-or-infinite-global-dimension"),
                "homogeneous_signature": serialize_bipartite_signature(orbit.signature),
                "covered_raw_tail_assignments": raw_tail_count,
                "relation_count_scope": ("degree-two-minimal-section-only"),
                "relation_valuation_capacity_certificate": (certificate.to_dict()),
            }
            if (
                not certificate.closes_prescribed_profile
                or pre_tail != expected
                or row.get("tail_slot_count") != slot_count
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
            ):
                _fail("the compact pre-tail closure changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="pre-tail-closure",
                pre_qpa_cover=expected_cover,
                relation_capacity_raw_tails=raw_tail_count,
            )

        slots = gf2_same_parity_tail_slots(
            orbit.signature,
            minimal,
            profile.arrows,
        )
        closure = row.get("zeroth_hochschild_homology_closure")
        templates = filtered_ideal_row_templates(
            profile.arrows,
            minimal,
            slots,
            len(profile.layers),
        )
        if isinstance(closure, dict) and isinstance(
            closure.get("affine_ideal_hh0_universal_certificate"),
            dict,
        ):
            certificate = gf2_bipartite_affine_ideal_hh0_universal_certificate(
                profile.arrows,
                templates,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
            expected_closure = _universal_zeroth_hochschild_homology_closure(
                homogeneous_orbit=orbit_index,
                certificate=certificate,
            )
            expected_cover = _empty_pre_qpa_cover()
            if (
                not certificate.closes_prescribed_profile
                or closure != expected_closure
                or row.get("tail_slot_count") != len(slots)
                or row.get("zeroth_hochschild_homology_closed_raw_tail_assignments")
                != certificate.tail_assignment_count
                or row.get("zeroth_hochschild_homology_closed_flat_tail_assignments")
                != 0
                or row.get("equal_ideal_classes") != 0
                or row.get("filtered_isomorphism_classes") != 0
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
            ):
                _fail("the compact universal HH0 closure changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="universal-hh0-closure",
                pre_qpa_cover=expected_cover,
                hh0_universal_raw_tails=certificate.tail_assignment_count,
            )

        family_closure = row.get("filtered_family_relation_socle_closure")
        if family_closure is not None:
            if not isinstance(family_closure, dict):
                _fail("the compact filtered-family relation-socle closure is malformed")
            recorded_certificate = family_closure.get(
                "filtered_family_relation_socle_certificate"
            )
            if not isinstance(recorded_certificate, dict):
                _fail(
                    "the compact filtered-family relation-socle certificate "
                    "is malformed"
                )
            if (
                recorded_certificate.get("method")
                == "complete-linear-flat-family-exact-rank-difference-v1"
            ):
                certificate = (
                    gf2_complete_linear_family_relation_socle_certificate(
                        profile.arrows,
                        (*profile.layers, (0, 0)),
                        minimal,
                        slots,
                        max_degree=len(profile.layers),
                        expected_quotient_dimension=profile.dimension,
                        ideal_row_templates=templates,
                    )
                )
            else:
                certificate = gf2_filtered_family_relation_socle_certificate(
                    profile.arrows,
                    minimal,
                    slots,
                    max_degree=len(profile.layers),
                    expected_quotient_dimension=profile.dimension,
                    ideal_row_templates=templates,
                )
            if certificate is None:
                _fail(
                    "the compact filtered-family relation-socle closure "
                    "does not reconstruct"
                )
            expected_closure = _filtered_family_relation_socle_closure(
                homogeneous_orbit=orbit_index,
                certificate=certificate,
            )
            expected_cover = _empty_pre_qpa_cover()
            if (
                not certificate.closes_prescribed_profile
                or family_closure != expected_closure
                or row.get("tail_slot_count") != len(slots)
                or row.get("filtered_family_relation_socle_closed_raw_tail_assignments")
                != certificate.raw_tail_assignment_count
                or row.get("equal_ideal_classes") != 0
                or row.get("filtered_isomorphism_classes") != 0
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
                or "tail_census" in row
            ):
                _fail("the compact filtered-family relation-socle closure changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="filtered-family-relation-socle-closure",
                pre_qpa_cover=expected_cover,
                filtered_family_relation_socle_raw_tails=(
                    certificate.raw_tail_assignment_count
                ),
            )

        gauge = row.get("single_jump_gauge_transitivity_closure")
        if gauge is not None:
            if not isinstance(gauge, dict):
                _fail("the compact gauge closure is malformed")
            certificate = gf2_single_jump_gauge_transitivity_certificate(
                orbit.signature,
                profile.arrows,
                profile.layers,
                minimal,
                slots,
            )
            relations = gf2_multi_filtered_relation_components(
                minimal,
                slots,
                0,
            )
            grading = gf2_component_positive_grading_certificate(
                relations,
                profile.arrows,
            )
            if certificate is None or grading is None:
                _fail("the compact gauge closure does not reconstruct")
            expected_gauge = {
                "closure": ("single-jump-gauge-transitivity-positive-grading"),
                "evidence": [
                    "cartan-determinant-counterexample:5",
                    "cartan-determinant-counterexample:50",
                ],
                "conclusion": ("profile-mismatch-or-infinite-global-dimension"),
                "homogeneous_signature": serialize_bipartite_signature(orbit.signature),
                "covered_raw_tail_assignments": (certificate.raw_tail_assignment_count),
                "covered_flat_tail_assignments": (
                    certificate.flat_tail_assignment_count
                ),
                "rejected_nonflat_tail_assignments": (
                    certificate.nonflat_tail_assignment_count
                ),
                "gauge_transitivity_certificate": certificate.to_dict(),
            }
            expected_cover = _gauge_pre_qpa_cover(
                certificate.flat_tail_assignment_count
            )
            if (
                gauge != expected_gauge
                or row.get("tail_slot_count") != len(slots)
                or row.get("flat_tail_assignments")
                != certificate.flat_tail_assignment_count
                or row.get("equal_ideal_classes") != 0
                or row.get("filtered_isomorphism_classes") != 1
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
            ):
                _fail("the compact gauge closure changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="single-jump-gauge-closure",
                pre_qpa_cover=expected_cover,
                flat_tails=certificate.flat_tail_assignment_count,
                filtered_classes=1,
                gauge_flat_tails=(certificate.flat_tail_assignment_count),
                gauge_nonflat_tails=(certificate.nonflat_tail_assignment_count),
            )

        census = stagewise_flat_tail_census(
            profile.arrows,
            profile.layers,
            minimal,
            slots,
        )
        recorded_census = row.get("tail_census")
        if not isinstance(recorded_census, dict):
            _fail("the compact exact tail census is malformed")
        expected_census = census.to_dict(
            include_terminal_flat_tails=(
                "terminal_flat_tails" in recorded_census
            )
        )
        if recorded_census != expected_census:
            _fail("the compact exact tail census changed")
        flat_tails = census.terminal_flat_tails
        if not flat_tails:
            expected_cover = _empty_pre_qpa_cover()
            if (
                row.get("tail_slot_count") != len(slots)
                or row.get("equal_ideal_classes") != 0
                or row.get("filtered_isomorphism_classes") != 0
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
            ):
                _fail("the compact empty flat-tail cover changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="empty-flat-cover",
                pre_qpa_cover=expected_cover,
            )

        if row.get("tail_slots") != [asdict(slot) for slot in slots]:
            _fail("the compact tail slots changed")

        hh0_closed = 0
        if closure is not None:
            if not isinstance(closure, dict):
                _fail("the compact evaluated HH0 closure is malformed")
            screen = gf2_bipartite_affine_ideal_hh0_screen(
                profile.arrows,
                templates,
                flat_tails,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
            expected_closure = _zeroth_hochschild_homology_closure(
                homogeneous_orbit=orbit_index,
                screen=screen,
            )
            if screen.closed_tail_count == 0 or closure != expected_closure:
                _fail("the compact evaluated HH0 closure changed")
            residual_flat_tails = screen.compatible_tails
            hh0_closed = screen.closed_tail_count
        else:
            residual_flat_tails = flat_tails
        if row.get(
            "zeroth_hochschild_homology_closed_flat_tail_assignments",
            0,
        ) != hh0_closed or row.get(
            "zeroth_hochschild_homology_compatible_flat_tail_assignments"
        ) != len(residual_flat_tails):
            _fail("the compact evaluated HH0 partition changed")

        if not residual_flat_tails:
            expected_cover = _empty_pre_qpa_cover()
            if (
                row.get("equal_ideal_classes") != 0
                or row.get("filtered_isomorphism_classes") != 0
                or row.get("filtered_action_steps") != 0
                or recorded_cover != expected_cover
            ):
                _fail("the compact HH0-closed tail cover changed")
            _validate_post_screen_rows(
                row,
                orbit_index=orbit_index,
                residuals=(),
            )
            return _base_orbit_audit(
                orbit=orbit,
                orbit_index=orbit_index,
                kind="evaluated-hh0-closure",
                pre_qpa_cover=expected_cover,
                flat_tails=len(flat_tails),
                hh0_closed_flat_tails=hh0_closed,
            )

        space = filtered_ideal_class_space(
            profile.arrows,
            minimal,
            slots,
            residual_flat_tails,
            max_degree=len(profile.layers),
            expected_quotient_dimension=profile.dimension,
        )
        generators = gf2_filtered_arrow_action_generators(
            orbit,
            profile.arrows,
            max_degree=len(profile.layers),
        )
        action_used = row.get("filtered_action_used")
        if not isinstance(action_used, bool):
            _fail("the compact filtered-action decision is malformed")
        if action_used:
            components = filtered_ideal_action_components(
                space,
                (generator.arrow_images for generator in generators),
                on_progress=(
                    None
                    if on_progress is None
                    else lambda current, total: on_progress(
                        {
                            "kind": "stage",
                            "stage": "compact-cover-filtered-action",
                            "current": current,
                            "total": total,
                            "detail": (
                                f"orbit {orbit_index}: "
                                f"{space.class_count} ideal classes"
                            ),
                        }
                    )
                ),
            )
            action_steps = space.class_count * len(generators)
        else:
            components = tuple((index,) for index in range(space.class_count))
            action_steps = 0
        if (
            row.get("equal_ideal_classes") != space.class_count
            or row.get("filtered_action_generator_count") != len(generators)
            or row.get("filtered_isomorphism_classes") != len(components)
            or row.get("filtered_action_steps") != action_steps
        ):
            _fail("the compact ideal/action-class cover changed")

        encoder = gf2_prepare_multi_filtered_relation_encoder(
            minimal,
            slots,
        )
        expected_cover, expected_residuals = _reconstruct_pre_qpa_cover(
            space=space,
            components=components,
            encoder=encoder,
            arrows=profile.arrows,
            loewy_length=len(profile.layers) + 1,
            orbit_index=orbit_index,
            on_progress=on_progress,
        )
        if recorded_cover != expected_cover:
            _fail("the compact pre-QPA screen summary changed")
        identities, post_counts = _validate_post_screen_rows(
            row,
            orbit_index=orbit_index,
            residuals=expected_residuals,
        )
        return _base_orbit_audit(
            orbit=orbit,
            orbit_index=orbit_index,
            kind="filtered-cover",
            pre_qpa_cover=expected_cover,
            post_outcomes=post_counts,
            residuals=identities,
            flat_tails=len(flat_tails),
            equal_classes=space.class_count,
            filtered_classes=len(components),
            action_steps=action_steps,
            hh0_closed_flat_tails=hh0_closed,
        )
    except ValueError:
        raise
    except (KeyError, RuntimeError, TypeError) as error:
        raise ValueError(
            f"compact orbit {orbit_index} reconstruction failed"
        ) from error


def _expected_presentation_counts(
    audits: tuple[CompactOrbitAudit, ...],
) -> dict[str, int]:
    pre = Counter()
    post = Counter()
    for audit in audits:
        pre.update(dict(audit.pre_qpa_closure_counts))
        post.update(dict(audit.post_screen_outcome_counts))
    return {
        "homogeneous_orbits": len(audits),
        "homogeneous_orbits_processed": len(audits),
        "relation_valuation_capacity_closed_homogeneous_orbits": sum(
            audit.kind == "pre-tail-closure" for audit in audits
        ),
        "relation_valuation_capacity_closed_raw_tail_assignments": sum(
            audit.relation_capacity_closed_raw_tail_assignments for audit in audits
        ),
        "certified_syzygy_recurrence_closed_homogeneous_orbits": sum(
            audit.kind == "certified-syzygy-recurrence-closure" for audit in audits
        ),
        "certified_syzygy_recurrence_covered_raw_tail_assignments": sum(
            audit.certified_syzygy_recurrence_covered_raw_tail_assignments
            for audit in audits
        ),
        "certified_syzygy_recurrence_rejected_nonflat_tail_assignments": sum(
            audit.certified_syzygy_recurrence_rejected_nonflat_tail_assignments
            for audit in audits
        ),
        "certified_syzygy_recurrence_closed_flat_tail_assignments": sum(
            audit.certified_syzygy_recurrence_closed_flat_tail_assignments
            for audit in audits
        ),
        "single_jump_gauge_transitivity_closed_homogeneous_orbits": sum(
            audit.kind == "single-jump-gauge-closure" for audit in audits
        ),
        "single_jump_gauge_transitivity_closed_flat_tail_assignments": sum(
            audit.gauge_closed_flat_tail_assignments for audit in audits
        ),
        "single_jump_gauge_transitivity_rejected_nonflat_tail_assignments": sum(
            audit.gauge_rejected_nonflat_tail_assignments for audit in audits
        ),
        "flat_tail_assignments": sum(audit.flat_tail_assignments for audit in audits),
        "equal_ideal_classes": sum(audit.equal_ideal_classes for audit in audits),
        "filtered_isomorphism_classes": sum(
            audit.filtered_isomorphism_classes for audit in audits
        ),
        "filtered_action_steps": sum(audit.filtered_action_steps for audit in audits),
        "zeroth_hochschild_homology_closed_homogeneous_orbits": sum(
            audit.kind == "universal-hh0-closure" for audit in audits
        ),
        "zeroth_hochschild_homology_closed_raw_tail_assignments": sum(
            audit.hh0_universal_closed_raw_tail_assignments for audit in audits
        ),
        "zeroth_hochschild_homology_closed_flat_tail_assignments": sum(
            audit.hh0_closed_flat_tail_assignments for audit in audits
        ),
        "filtered_family_relation_socle_closed_homogeneous_orbits": sum(
            audit.kind == "filtered-family-relation-socle-closure" for audit in audits
        ),
        "filtered_family_relation_socle_closed_raw_tail_assignments": sum(
            audit.filtered_family_relation_socle_closed_raw_tail_assignments
            for audit in audits
        ),
        "positive_grading_representatives": (
            pre["positive-grading"] + post["positive-grading-reduced-groebner"]
        ),
        "quadratic_top_socle_representatives": pre["quadratic-top-socle"],
        "minimal_relation_socle_representatives": (
            pre["minimal-relation-simple-summand"]
            + post["minimal-relation-simple-summand"]
        ),
        "saorin_guard_representatives": post["saorin-guard-reduced-groebner"],
        "syzygy_recurrence_representatives": post["syzygy-recurrence-qpa"],
        "qpa_representatives": post["qpa-bounded-resolution"],
    }


def audit_compact_presentation_cover(
    presentation: object,
    profile: RankTwoProfile,
    *,
    on_progress: CompactProgressCallback | None = None,
    load_orbit_audit: CompactOrbitAuditLoader | None = None,
    save_orbit_audit: CompactOrbitAuditSaver | None = None,
) -> CompactPresentationAudit:
    """Audit one complete schema-v19 presentation cover exactly.

    Optional load/save callbacks provide an orbit-granular resumability
    boundary.  The caller is responsible for tying cached rows to the exact
    immutable source artifact; all loaded totals are still checked against the
    presentation-level accounting below.
    """

    if not isinstance(presentation, dict):
        _fail("a compact presentation cover must be an object")
    if presentation.get("schema") != PRESENTATION_SCHEMA:
        _fail("the compact presentation schema changed")
    if presentation.get("profile") != profile.id:
        _fail("the compact presentation profile changed")
    if presentation.get("complete") is not True:
        _fail("only a complete compact presentation cover is reusable")
    if any(key in presentation for key in ("theory_rows", "qpa_rows")):
        _fail("a compact presentation retains a legacy flattened row list")
    rows = presentation.get("orbits")
    counts = presentation.get("counts")
    if not isinstance(rows, list) or not isinstance(counts, dict):
        _fail("the compact presentation orbit cover is malformed")
    if [
        row.get("homogeneous_orbit") if isinstance(row, dict) else None for row in rows
    ] != list(range(1, len(rows) + 1)):
        _fail("compact homogeneous-orbit indices are not contiguous")

    if on_progress is not None and rows:
        on_progress(
            {
                "kind": "stage",
                "stage": "compact-cover-orbits",
                "current": 0,
                "total": len(rows),
                "detail": "reconstructing exact compact checkpoint",
            }
        )
    audit_rows = []
    for orbit_index, row in enumerate(rows, start=1):
        cached = (
            load_orbit_audit(orbit_index)
            if load_orbit_audit is not None
            else None
        )
        if cached is not None and cached.homogeneous_orbit != orbit_index:
            _fail("a cached compact audit belongs to a different orbit")
        audit = cached
        if audit is None:
            audit = audit_compact_presentation_orbit(
                row,
                profile,
                on_progress=on_progress,
            )
            if save_orbit_audit is not None:
                save_orbit_audit(audit)
        audit_rows.append(audit)
        if on_progress is not None:
            on_progress(
                {
                    "kind": "stage",
                    "stage": "compact-cover-orbits",
                    "current": orbit_index,
                    "total": len(rows),
                    "detail": (
                        "reusing exact per-orbit audit checkpoint"
                        if cached is not None
                        else "reconstructing exact compact checkpoint"
                    ),
                }
            )
    audits = tuple(audit_rows)
    expected_counts = _expected_presentation_counts(audits)
    for key, expected in expected_counts.items():
        if counts.get(key) != expected:
            _fail(f"compact presentation count {key!r} changed")

    candidate_rows = [
        post_screen_row
        for orbit_row in rows
        for post_screen_row in orbit_row["post_screen_rows"]
        if post_screen_row.get("outcome_kind") == "candidate"
    ]
    if candidate_rows:
        if (
            presentation.get("decision") != "candidate"
            or presentation.get("candidate") != candidate_rows[0]
        ):
            _fail("the compact top-level candidate linkage changed")
    elif (
        presentation.get("decision") != "closed"
        or presentation.get("candidate") is not None
    ):
        _fail("a compact closed cover has a top-level candidate")

    hh0_closures = [
        row["zeroth_hochschild_homology_closure"]
        for row in rows
        if isinstance(row, dict)
        and isinstance(
            row.get("zeroth_hochschild_homology_closure"),
            dict,
        )
    ]
    gauge_closures = [
        row["single_jump_gauge_transitivity_closure"]
        for row in rows
        if isinstance(row, dict)
        and isinstance(
            row.get("single_jump_gauge_transitivity_closure"),
            dict,
        )
    ]
    filtered_family_relation_socle_closures = [
        row["filtered_family_relation_socle_closure"]
        for row in rows
        if isinstance(row, dict)
        and isinstance(
            row.get("filtered_family_relation_socle_closure"),
            dict,
        )
    ]
    if (
        presentation.get("zeroth_hochschild_homology_closures", []) != hh0_closures
        or presentation.get(
            "single_jump_gauge_transitivity_closures",
            [],
        )
        != gauge_closures
        or presentation.get(
            "filtered_family_relation_socle_closures",
            [],
        )
        != filtered_family_relation_socle_closures
    ):
        _fail("a compact flattened orbit-closure list changed")

    residuals = tuple(residual for audit in audits for residual in audit.residuals)
    return CompactPresentationAudit(
        profile=profile.id,
        orbits=audits,
        residuals=residuals,
    )
