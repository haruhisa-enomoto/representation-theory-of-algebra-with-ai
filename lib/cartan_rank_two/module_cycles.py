"""Exact coordinate-module syzygy cycles for binary rank-two presentations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Sequence

import qpa as qpa_engine

from lib.syzygy_cycles_qpa import find_syzygy_summand_cycle


CoordinateModuleCycleStatus = Literal[
    "cycle_certified",
    "not_a_module",
    "zero_module",
    "projective_module",
    "syzygy_terminated",
    "target_dimension_cap",
    "no_recurrence",
]
ModuleTemplateHarvestStatus = Literal[
    "templates_harvested",
    "no_cycle_within_bound",
    "cycle_outside_template_bounds",
]

GF2_MODULE_RECURRENCE_TEMPLATE_SCHEMA = (
    "gf2-module-recurrence-template-v1"
)
GF2_MODULE_RECURRENCE_REPLAY_SCHEMA = (
    "gf2-module-recurrence-replay-v1"
)
GF2_MODULE_TEMPLATE_HARVEST_SCHEMA = (
    "gf2-module-template-harvest-v1"
)

GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR = (1, 4)
GF2_3X2_COORDINATE_MODULE_ACTIONS = (
    ("x0", ((0, 1, 0, 0),)),
    ("x1", ((0, 0, 1, 0),)),
    ("x2", ((0, 0, 0, 1),)),
    ("y0", ((1,), (0,), (0,), (0,))),
    ("y1", ((0,), (0,), (0,), (0,))),
)


def _matrix(
    value: Sequence[Sequence[int]],
) -> tuple[tuple[int, ...], ...]:
    try:
        matrix = tuple(tuple(row) for row in value)
    except TypeError as error:
        raise ValueError("arrow matrices must be rectangular bit matrices") from error
    if any(
        not isinstance(entry, int)
        or isinstance(entry, bool)
        or entry not in {0, 1}
        for row in matrix
        for entry in row
    ):
        raise ValueError("GF(2) arrow matrices must contain only integer bits")
    widths = {len(row) for row in matrix}
    if len(widths) > 1:
        raise ValueError("arrow matrices must be rectangular")
    return matrix


def _canonical_arrow_matrix(
    value: Sequence[Sequence[int]],
    *,
    source_dimension: int,
    target_dimension: int,
) -> tuple[tuple[int, ...], ...]:
    matrix = _matrix(value)
    if source_dimension and target_dimension:
        return matrix
    if any(entry for row in matrix for entry in row):
        raise ValueError(
            "an arrow incident with a zero-dimensional vertex must act by zero"
        )
    if source_dimension == 0:
        return ()
    return tuple(() for _row in range(source_dimension))


@dataclass(frozen=True)
class GF2ModuleRecurrenceTemplate:
    """One coordinate right-module proposal with a positive recurrence depth."""

    ordered_vertices: tuple[str, ...]
    ordered_arrows: tuple[tuple[str, str, str], ...]
    dimension_vector: tuple[int, ...]
    arrow_matrices: tuple[tuple[tuple[int, ...], ...], ...]
    recurrence_depth: int
    field: str = "GF(2)"
    module_side: str = "right"
    path_multiplication: str = "left-to-right"

    def __post_init__(self) -> None:
        if self.field != "GF(2)":
            raise ValueError("the maintained module templates require GF(2)")
        if self.module_side != "right":
            raise ValueError("the maintained module templates are right modules")
        if self.path_multiplication != "left-to-right":
            raise ValueError("unknown path-multiplication convention")
        if (
            not self.ordered_vertices
            or any(
                not isinstance(vertex, str) or not vertex
                for vertex in self.ordered_vertices
            )
            or len(set(self.ordered_vertices)) != len(self.ordered_vertices)
        ):
            raise ValueError("ordered_vertices must be distinct nonempty names")
        if (
            len(self.dimension_vector) != len(self.ordered_vertices)
            or not any(self.dimension_vector)
            or any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value < 0
                for value in self.dimension_vector
            )
        ):
            raise ValueError(
                "dimension_vector must be a nonzero nonnegative vector "
                "on the ordered vertices"
            )
        if (
            not isinstance(self.recurrence_depth, int)
            or isinstance(self.recurrence_depth, bool)
            or self.recurrence_depth <= 0
        ):
            raise ValueError("recurrence_depth must be a positive integer")
        if len(self.ordered_arrows) != len(self.arrow_matrices):
            raise ValueError("every ordered arrow needs exactly one matrix")
        if any(
            len(arrow) != 3
            or any(not isinstance(value, str) or not value for value in arrow)
            for arrow in self.ordered_arrows
        ):
            raise ValueError(
                "ordered arrows must be named endpoint triples "
                "on ordered_vertices"
            )
        if len({arrow[2] for arrow in self.ordered_arrows}) != len(
            self.ordered_arrows
        ):
            raise ValueError("ordered arrow names must be distinct")
        vertex_indices = {
            vertex: index for index, vertex in enumerate(self.ordered_vertices)
        }
        for arrow, matrix in zip(
            self.ordered_arrows,
            self.arrow_matrices,
            strict=True,
        ):
            if (
                arrow[0] not in vertex_indices
                or arrow[1] not in vertex_indices
            ):
                raise ValueError(
                    "ordered arrows must be named endpoint triples "
                    "on ordered_vertices"
                )
            source_dimension = self.dimension_vector[vertex_indices[arrow[0]]]
            target_dimension = self.dimension_vector[vertex_indices[arrow[1]]]
            if (
                len(matrix) != source_dimension
                or any(len(row) != target_dimension for row in matrix)
            ):
                raise ValueError(
                    "an arrow matrix shape disagrees with the dimension vector"
                )
            if any(
                not isinstance(entry, int)
                or isinstance(entry, bool)
                or entry not in {0, 1}
                for row in matrix
                for entry in row
            ):
                raise ValueError(
                    "GF(2) arrow matrices must contain only integer bits"
                )

    @classmethod
    def from_parts(
        cls,
        *,
        ordered_vertices: Sequence[str],
        ordered_arrows: Sequence[Sequence[str]],
        dimension_vector: Sequence[int],
        arrow_matrices: Sequence[Sequence[Sequence[int]]],
        recurrence_depth: int,
    ) -> GF2ModuleRecurrenceTemplate:
        """Validate and freeze serialized template parts."""

        try:
            arrows = tuple(tuple(arrow) for arrow in ordered_arrows)
            matrices = tuple(_matrix(matrix) for matrix in arrow_matrices)
            dimensions = tuple(dimension_vector)
            vertices = tuple(ordered_vertices)
        except TypeError as error:
            raise ValueError("malformed GF(2) module template") from error
        return cls(
            ordered_vertices=vertices,
            ordered_arrows=arrows,
            dimension_vector=dimensions,
            arrow_matrices=matrices,
            recurrence_depth=recurrence_depth,
        )

    @classmethod
    def from_dict(
        cls,
        value: dict[str, object],
    ) -> GF2ModuleRecurrenceTemplate:
        """Reconstruct a template only from its exact maintained schema."""

        if not isinstance(value, dict):
            raise ValueError("a serialized module template must be a mapping")
        if (
            value.get("schema") != GF2_MODULE_RECURRENCE_TEMPLATE_SCHEMA
            or value.get("field") != "GF(2)"
            or value.get("module_side") != "right"
            or value.get("path_multiplication") != "left-to-right"
        ):
            raise ValueError("unknown or incompatible module-template schema")
        return cls.from_parts(
            ordered_vertices=value.get("ordered_vertices"),  # type: ignore[arg-type]
            ordered_arrows=value.get("ordered_arrows"),  # type: ignore[arg-type]
            dimension_vector=value.get("dimension_vector"),  # type: ignore[arg-type]
            arrow_matrices=value.get("arrow_matrices"),  # type: ignore[arg-type]
            recurrence_depth=value.get("recurrence_depth"),  # type: ignore[arg-type]
        )

    def to_dict(self) -> dict[str, object]:
        """Return the exact portable coordinate template."""

        return {
            "schema": GF2_MODULE_RECURRENCE_TEMPLATE_SCHEMA,
            "field": self.field,
            "module_side": self.module_side,
            "path_multiplication": self.path_multiplication,
            "ordered_vertices": list(self.ordered_vertices),
            "ordered_arrows": [list(arrow) for arrow in self.ordered_arrows],
            "dimension_vector": list(self.dimension_vector),
            "arrow_matrices": [
                [list(row) for row in matrix]
                for matrix in self.arrow_matrices
            ],
            "recurrence_depth": self.recurrence_depth,
        }


@dataclass(frozen=True)
class GF2ModuleTemplateHarvest:
    """Bounded cycle discovery with source-tested coordinate templates."""

    status: ModuleTemplateHarvestStatus
    templates: tuple[GF2ModuleRecurrenceTemplate, ...]
    source_replays: tuple[dict[str, object], ...]
    discovery_certificate: dict[str, object]
    bounds: dict[str, int]

    def to_dict(self) -> dict[str, object]:
        return {
            "schema": GF2_MODULE_TEMPLATE_HARVEST_SCHEMA,
            "status": self.status,
            "bounds": dict(self.bounds),
            "templates": [template.to_dict() for template in self.templates],
            "source_replays": list(self.source_replays),
            "discovery_certificate": self.discovery_certificate,
        }


def _integer_actions() -> list[tuple[str, list[list[int]]]]:
    return [
        (name, [list(row) for row in matrix])
        for name, matrix in GF2_3X2_COORDINATE_MODULE_ACTIONS
    ]


def _module_record(module: Any) -> dict[str, object]:
    return {
        "dimension_vector": [
            int(value) for value in module.dimension_vector
        ],
        "is_zero": bool(module.is_zero),
        "is_projective": bool(module.is_projective),
        "is_indecomposable": module.is_indecomposable is True,
    }


def _template_record() -> dict[str, object]:
    return {
        "field": "GF(2)",
        "arrow_counts": [3, 2],
        "arrow_order": ["x0", "x1", "x2", "y0", "y1"],
        "dimension_vector": list(
            GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR
        ),
        "arrow_matrices": {
            name: [list(row) for row in matrix]
            for name, matrix in GF2_3X2_COORDINATE_MODULE_ACTIONS
        },
    }


def _coordinate_module(quotient: Any) -> Any:
    return quotient.module_from_integer_matrices(
        list(GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR),
        _integer_actions(),
    )


def _quotient_schema(
    quotient: Any,
) -> tuple[tuple[str, ...], tuple[tuple[str, str, str], ...]]:
    if str(quotient.field) != "GF(2)":
        raise ValueError("module-template replay requires a GF(2) quotient")
    try:
        vertices = tuple(quotient.quiver.vertices)
        arrows = tuple(tuple(arrow) for arrow in quotient.quiver.arrows)
    except (AttributeError, TypeError) as error:
        raise TypeError("quotient must expose an ordered QPA quiver") from error
    if any(not isinstance(vertex, str) for vertex in vertices) or any(
        len(arrow) != 3 or any(not isinstance(value, str) for value in arrow)
        for arrow in arrows
    ):
        raise TypeError("QPA quiver names and arrow endpoints must be strings")
    return vertices, arrows


def _module_from_template(
    quotient: Any,
    template: GF2ModuleRecurrenceTemplate,
) -> Any:
    vertices, arrows = _quotient_schema(quotient)
    if (
        vertices != template.ordered_vertices
        or arrows != template.ordered_arrows
    ):
        raise ValueError(
            "the template field, vertex order, or ordered arrow schema "
            "does not match the target quotient"
        )
    vertex_indices = {
        vertex: index for index, vertex in enumerate(template.ordered_vertices)
    }
    actions = []
    for arrow, matrix in zip(
        template.ordered_arrows,
        template.arrow_matrices,
        strict=True,
    ):
        if (
            template.dimension_vector[vertex_indices[arrow[0]]] == 0
            or template.dimension_vector[vertex_indices[arrow[1]]] == 0
        ):
            continue
        actions.append(
            (
                arrow[2],
                [list(row) for row in matrix],
            )
        )
    return quotient.module_from_integer_matrices(
        list(template.dimension_vector),
        actions,
    )


def replay_gf2_module_recurrence(
    quotient: Any,
    template: GF2ModuleRecurrenceTemplate,
    *,
    fresh_replay: bool = True,
    max_target_dimension: int = 256,
) -> dict[str, object]:
    """Reconstruct and directly replay ``M | Omega^d(M)`` on one quotient.

    A positive result is a target-specific certificate.  Every nonpositive
    status is only a failed screen and has no homological closing force.
    Malformed templates, quiver-schema mismatches, and engine errors raise.
    """

    if not isinstance(template, GF2ModuleRecurrenceTemplate):
        raise TypeError("template must be a GF2ModuleRecurrenceTemplate")
    if not isinstance(fresh_replay, bool):
        raise ValueError("fresh_replay must be boolean")
    if (
        not isinstance(max_target_dimension, int)
        or isinstance(max_target_dimension, bool)
        or max_target_dimension < 0
    ):
        raise ValueError(
            "max_target_dimension must be a nonnegative integer"
        )
    template_record = template.to_dict()
    bounds = {"max_target_dimension": max_target_dimension}
    try:
        module = _module_from_template(quotient, template)
    except qpa_engine.RelationNotSatisfiedError:
        return {
            "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
            "status": "not_a_module",
            "bounds": bounds,
            "template": template_record,
        }
    module_dimensions = tuple(int(value) for value in module.dimension_vector)
    if module_dimensions != template.dimension_vector:
        raise RuntimeError("QPA changed the reconstructed module dimension vector")
    module_record = {
        "dimension_vector": list(module_dimensions),
        "is_zero": bool(module.is_zero),
        "is_projective": bool(module.is_projective),
    }
    if module.is_zero:
        return {
            "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
            "status": "zero_module",
            "bounds": bounds,
            "template": template_record,
            "module": module_record,
        }
    if module.is_projective:
        return {
            "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
            "status": "projective_module",
            "bounds": bounds,
            "template": template_record,
            "module": module_record,
        }

    target = module
    syzygy_trace = []
    for depth in range(1, template.recurrence_depth + 1):
        target = target.first_syzygy()
        target_dimensions = [
            int(value) for value in target.dimension_vector
        ]
        trace_row = {
            "depth": depth,
            "dimension_vector": target_dimensions,
            "is_zero": bool(target.is_zero),
            "is_projective": bool(target.is_projective),
        }
        syzygy_trace.append(trace_row)
        if trace_row["is_zero"] or trace_row["is_projective"]:
            return {
                "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
                "status": "syzygy_terminated",
                "bounds": bounds,
                "template": template_record,
                "module": module_record,
                "syzygy_trace": syzygy_trace,
            }
        if sum(target_dimensions) > max_target_dimension:
            return {
                "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
                "status": "target_dimension_cap",
                "bounds": bounds,
                "template": template_record,
                "module": module_record,
                "syzygy_trace": syzygy_trace,
            }
    recurrence = bool(module.is_direct_summand_of(target))
    recurrence_record = {
        "source_dimension_vector": list(template.dimension_vector),
        "target_syzygy_depth": template.recurrence_depth,
        "syzygy_trace": syzygy_trace,
        "target_dimension_vector": [
            int(value) for value in target.dimension_vector
        ],
        "qpa_direct_summand_test": recurrence,
    }
    if not recurrence:
        return {
            "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
            "status": "no_recurrence",
            "bounds": bounds,
            "template": template_record,
            "module": module_record,
            "recurrence": recurrence_record,
        }

    if fresh_replay:
        replay_module = _module_from_template(quotient, template)
        replay_target = replay_module
        for _depth in range(template.recurrence_depth):
            replay_target = replay_target.first_syzygy()
        if not replay_module.is_direct_summand_of(replay_target):
            raise RuntimeError("the module recurrence failed fresh QPA replay")
    recurrence_record["qpa_direct_summand_test_replayed"] = fresh_replay
    recurrence_record["qpa_direct_summand_verification_runs"] = (
        2 if fresh_replay else 1
    )
    return {
        "schema": GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
        "status": "cycle_certified",
        "bounds": bounds,
        "template": template_record,
        "module": module_record,
        "recurrence": recurrence_record,
    }


def harvest_gf2_cycle_module_templates(
    quotient: Any,
    *,
    max_nodes: int = 16,
    max_expansions: int = 16,
    max_module_dimension: int = 64,
    max_search_module_dimension: int = 256,
    max_replay_target_dimension: int = 256,
    max_recurrence_depth: int = 8,
) -> GF2ModuleTemplateHarvest:
    """Harvest every bounded cycle rotation as an exact GF(2) template.

    The graph search proves a cycle only on the discovery quotient.  Each
    emitted coordinate template is reconstructed there and its compressed
    whole-module recurrence is directly tested before return.
    """

    bounds = {
        "max_nodes": max_nodes,
        "max_expansions": max_expansions,
        "max_module_dimension": max_module_dimension,
        "max_search_module_dimension": max_search_module_dimension,
        "max_replay_target_dimension": max_replay_target_dimension,
        "max_recurrence_depth": max_recurrence_depth,
    }
    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for value in bounds.values()
    ):
        raise ValueError("module-template harvest bounds must be nonnegative integers")
    vertices, arrows = _quotient_schema(quotient)
    certificate = find_syzygy_summand_cycle(
        quotient,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
        max_module_dimension=max_search_module_dimension,
        include_module_data=True,
    )
    certificate_record = certificate.to_dict()
    if certificate.status != "cycle_certified" or certificate.cycle is None:
        return GF2ModuleTemplateHarvest(
            status="no_cycle_within_bound",
            templates=(),
            source_replays=(),
            discovery_certificate=certificate_record,
            bounds=bounds,
        )
    recurrence_depth = certificate.cycle_length
    if recurrence_depth is None or recurrence_depth <= 0:
        raise RuntimeError("a certified directed cycle has no positive length")
    if recurrence_depth > max_recurrence_depth:
        return GF2ModuleTemplateHarvest(
            status="cycle_outside_template_bounds",
            templates=(),
            source_replays=(),
            discovery_certificate=certificate_record,
            bounds=bounds,
        )

    templates = []
    source_replays = []
    seen = set()
    outside_dimension_bound = False
    for node_index in certificate.cycle[:-1]:
        node = certificate.nodes[node_index]
        if node.arrow_matrices is None:
            raise RuntimeError("cycle discovery omitted requested module matrices")
        if sum(node.dimension_vector) > max_module_dimension:
            outside_dimension_bound = True
            continue
        vertex_indices = {
            vertex: index for index, vertex in enumerate(vertices)
        }
        try:
            matrices = tuple(
                _canonical_arrow_matrix(
                    matrix,
                    source_dimension=node.dimension_vector[
                        vertex_indices[arrow[0]]
                    ],
                    target_dimension=node.dimension_vector[
                        vertex_indices[arrow[1]]
                    ],
                )
                for arrow, matrix in zip(
                    arrows,
                    node.arrow_matrices,
                    strict=True,
                )
            )
        except ValueError as error:
            raise RuntimeError(
                "cycle discovery did not expose exact GF(2) matrices"
            ) from error
        template = GF2ModuleRecurrenceTemplate(
            ordered_vertices=vertices,
            ordered_arrows=arrows,
            dimension_vector=node.dimension_vector,
            arrow_matrices=matrices,
            recurrence_depth=recurrence_depth,
        )
        if template in seen:
            continue
        seen.add(template)
        replay = replay_gf2_module_recurrence(
            quotient,
            template,
            fresh_replay=False,
            max_target_dimension=max_replay_target_dimension,
        )
        if replay["status"] == "target_dimension_cap":
            outside_dimension_bound = True
            continue
        if replay["status"] != "cycle_certified":
            raise RuntimeError(
                "a serialized cycle rotation failed source recurrence replay"
            )
        templates.append(template)
        source_replays.append(replay)
    return GF2ModuleTemplateHarvest(
        status=(
            "templates_harvested"
            if templates
            else (
                "cycle_outside_template_bounds"
                if outside_dimension_bound
                else "no_cycle_within_bound"
            )
        ),
        templates=tuple(templates),
        source_replays=tuple(source_replays),
        discovery_certificate=certificate_record,
        bounds=bounds,
    )


def gf2_3x2_coordinate_module_cycle_screen(
    quotient: Any,
) -> dict[str, object]:
    """Test one fixed right module for a syzygy recurrence.

    The coordinate template is meaningful for the maintained two-vertex
    quiver with three arrows ``x0,x1,x2: v0 -> v1`` and two arrows
    ``y0,y1: v1 -> v0``.  A positive result certifies
    ``M | Omega^2(M)`` and hence infinite global dimension.  It does not
    require the stronger, presentation-dependent fact that ``M`` is
    accessible from a chosen simple syzygy.

    The direct-summand edge is recomputed from a freshly constructed template
    module before a certificate is returned.  Every nonpositive status is
    only a failed bounded screen and has no homological implication.
    """

    template = _template_record()
    try:
        module = _coordinate_module(quotient)
    except qpa_engine.RelationNotSatisfiedError:
        return {
            "schema": "gf2-3x2-coordinate-module-cycle-screen-v1",
            "status": "not_a_module",
            "template": template,
        }

    module_record = _module_record(module)
    if module_record["is_zero"]:
        return {
            "schema": "gf2-3x2-coordinate-module-cycle-screen-v1",
            "status": "zero_module",
            "template": template,
            "module": module_record,
        }
    if module_record["is_projective"]:
        return {
            "schema": "gf2-3x2-coordinate-module-cycle-screen-v1",
            "status": "projective_module",
            "template": template,
            "module": module_record,
        }

    first_syzygy = module.first_syzygy()
    second_syzygy = first_syzygy.first_syzygy()
    recurrence = bool(module.is_direct_summand_of(second_syzygy))
    recurrence_record = {
        "source_dimension_vector": list(
            GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR
        ),
        "target_syzygy_depth": 2,
        "first_syzygy_dimension_vector": [
            int(value) for value in first_syzygy.dimension_vector
        ],
        "target_dimension_vector": [
            int(value) for value in second_syzygy.dimension_vector
        ],
        "qpa_direct_summand_test": recurrence,
    }
    if not recurrence:
        return {
            "schema": "gf2-3x2-coordinate-module-cycle-screen-v1",
            "status": "no_recurrence",
            "template": template,
            "module": module_record,
            "recurrence": recurrence_record,
        }

    replay_module = _coordinate_module(quotient)
    replay_second_syzygy = (
        replay_module.first_syzygy().first_syzygy()
    )
    if not replay_module.is_direct_summand_of(replay_second_syzygy):
        raise RuntimeError(
            "the coordinate-module recurrence edge failed QPA replay"
        )
    recurrence_record["qpa_direct_summand_test_replayed"] = True
    return {
        "schema": "gf2-3x2-coordinate-module-cycle-screen-v1",
        "status": "cycle_certified",
        "template": template,
        "module": module_record,
        "recurrence": recurrence_record,
    }
