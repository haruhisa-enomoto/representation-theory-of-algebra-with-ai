"""Strict TOML loading for the Cartan finite-stratum runner."""

from __future__ import annotations

import math
import re
import tomllib
from pathlib import Path
from typing import Any, Iterable, Mapping

from .models import (
    BettiBoundSpec,
    BoundProviderSpec,
    CaseSpec,
    ProfileSpec,
    ResourceSpec,
    RunnerConfig,
    StageSpec,
    field_scope_applies,
)


_IDENTIFIER = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
_PROVENANCE = {
    "profile-universal",
    "family-universal",
    "finite-field-cover",
}
_ADAPTERS = {
    "d22-numerical",
    "d24-empty-p8-p109",
    "d24-p142",
    "d25-p18",
    "d25-p2-method0",
}
_CONTROLS = {
    "a2-path",
    "radical-square-zero-a4",
    "two-cycle-one-relation",
    "radical-square-zero-two-cycle",
}


def _transpose(matrix):
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def _determinant(matrix) -> int:
    size = len(matrix)
    if size == 0:
        return 1
    if size == 1:
        return matrix[0][0]
    return sum(
        (-1) ** column
        * matrix[0][column]
        * _determinant(
            tuple(
                tuple(row[index] for index in range(size) if index != column)
                for row in matrix[1:]
            )
        )
        for column in range(size)
    )


def _table(value: object, where: str) -> Mapping[str, Any]:
    if not isinstance(value, dict):
        raise TypeError(f"{where} must be a TOML table")
    return value


def _tables(value: object, where: str) -> tuple[Mapping[str, Any], ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or any(not isinstance(row, dict) for row in value):
        raise TypeError(f"{where} must be an array of TOML tables")
    return tuple(value)


def _reject_unknown(
    table: Mapping[str, Any],
    allowed: Iterable[str],
    where: str,
) -> None:
    unknown = sorted(set(table) - set(allowed))
    if unknown:
        raise ValueError(f"unknown keys in {where}: {', '.join(unknown)}")


def _required(table: Mapping[str, Any], key: str, where: str) -> object:
    try:
        return table[key]
    except KeyError as error:
        raise ValueError(f"{where} is missing required key {key!r}") from error


def _string(value: object, where: str) -> str:
    if not isinstance(value, str) or not value:
        raise TypeError(f"{where} must be a nonempty string")
    return value


def _identifier(value: object, where: str) -> str:
    answer = _string(value, where)
    if not _IDENTIFIER.fullmatch(answer):
        raise ValueError(f"{where} must use lowercase letters, digits, '.', '_' or '-'")
    return answer


def _integer(value: object, where: str, *, minimum: int | None = None) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{where} must be an integer")
    if minimum is not None and value < minimum:
        raise ValueError(f"{where} must be at least {minimum}")
    return value


def _number(
    value: object,
    where: str,
    *,
    positive: bool = False,
) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(f"{where} must be a number")
    answer = float(value)
    if not math.isfinite(answer):
        raise ValueError(f"{where} must be finite")
    if positive and answer <= 0:
        raise ValueError(f"{where} must be positive")
    return answer


def _boolean(value: object, where: str) -> bool:
    if not isinstance(value, bool):
        raise TypeError(f"{where} must be true or false")
    return value


def _choice(
    value: object,
    choices: set[str],
    where: str,
) -> str:
    answer = _string(value, where)
    if answer not in choices:
        raise ValueError(f"{where} must be one of {', '.join(sorted(choices))}")
    return answer


def _string_tuple(value: object, where: str) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise TypeError(f"{where} must be an array of strings")
    return tuple(_string(item, f"{where} item") for item in value)


def _integer_tuple(
    value: object,
    where: str,
    *,
    minimum: int = 0,
) -> tuple[int, ...]:
    if not isinstance(value, list):
        raise TypeError(f"{where} must be an array of integers")
    return tuple(_integer(item, f"{where} item", minimum=minimum) for item in value)


def _matrix(value: object, where: str, *, size: int | None = None):
    if not isinstance(value, list) or not value:
        raise TypeError(f"{where} must be a nonempty square matrix")
    if size is None:
        size = len(value)
    if len(value) != size:
        raise ValueError(f"{where} must have {size} rows")
    rows = []
    for row_index, row in enumerate(value):
        if not isinstance(row, list) or len(row) != size:
            raise ValueError(f"{where} row {row_index} must have length {size}")
        rows.append(
            tuple(
                _integer(
                    entry,
                    f"{where}[{row_index}][{column_index}]",
                    minimum=0,
                )
                for column_index, entry in enumerate(row)
            )
        )
    return tuple(rows)


def _resources(raw: object) -> ResourceSpec:
    table = _table(raw, "resources")
    _reject_unknown(
        table,
        {
            "workers",
            "job_timeout_seconds",
            "memory_budget_gib",
            "per_job_memory_gib",
            "min_free_disk_gib",
            "poll_seconds",
            "stop_on_candidate",
        },
        "resources",
    )
    resources = ResourceSpec(
        workers=_integer(table.get("workers", 8), "resources.workers", minimum=1),
        job_timeout_seconds=_number(
            table.get("job_timeout_seconds", 1800),
            "resources.job_timeout_seconds",
            positive=True,
        ),
        memory_budget_gib=_number(
            table.get("memory_budget_gib", 28),
            "resources.memory_budget_gib",
            positive=True,
        ),
        per_job_memory_gib=_number(
            table.get("per_job_memory_gib", 8),
            "resources.per_job_memory_gib",
            positive=True,
        ),
        min_free_disk_gib=_number(
            table.get("min_free_disk_gib", 30),
            "resources.min_free_disk_gib",
            positive=True,
        ),
        poll_seconds=_number(
            table.get("poll_seconds", 0.25),
            "resources.poll_seconds",
            positive=True,
        ),
        stop_on_candidate=_boolean(
            table.get("stop_on_candidate", True),
            "resources.stop_on_candidate",
        ),
    )
    if resources.per_job_memory_gib > resources.memory_budget_gib:
        raise ValueError(
            "resources.per_job_memory_gib cannot exceed resources.memory_budget_gib"
        )
    return resources


def _bound(raw: Mapping[str, Any], profile_id: str) -> BettiBoundSpec:
    where = f"profile {profile_id} bound"
    _reject_unknown(
        raw,
        {
            "id",
            "role",
            "side",
            "simple",
            "degree",
            "vertex",
            "upper",
            "provenance",
            "field_scope",
            "evidence",
        },
        where,
    )
    return BettiBoundSpec(
        id=_identifier(_required(raw, "id", where), f"{where}.id"),
        role=_choice(
            _required(raw, "role", where),
            {"base", "cut"},
            f"{where}.role",
        ),
        side=_choice(
            _required(raw, "side", where),
            {"left", "right"},
            f"{where}.side",
        ),
        simple=_integer(
            _required(raw, "simple", where),
            f"{where}.simple",
            minimum=0,
        ),
        degree=_integer(
            _required(raw, "degree", where),
            f"{where}.degree",
            minimum=0,
        ),
        vertex=_integer(
            _required(raw, "vertex", where),
            f"{where}.vertex",
            minimum=0,
        ),
        upper=_integer(
            _required(raw, "upper", where),
            f"{where}.upper",
            minimum=0,
        ),
        provenance=_choice(
            _required(raw, "provenance", where),
            _PROVENANCE,
            f"{where}.provenance",
        ),
        field_scope=_string(
            _required(raw, "field_scope", where),
            f"{where}.field_scope",
        ),
        evidence=_string(
            _required(raw, "evidence", where),
            f"{where}.evidence",
        ),
    )


def _bound_provider(
    raw: Mapping[str, Any],
    profile_id: str,
) -> BoundProviderSpec:
    where = f"profile {profile_id} bound provider"
    _reject_unknown(
        raw,
        {
            "id",
            "kind",
            "role",
            "provenance",
            "field_scope",
            "evidence",
            "relation_layers",
            "sides",
        },
        where,
    )
    kind = _choice(
        _required(raw, "kind", where),
        {"rank-two-overlap-capacity", "bipartite-relation-layers"},
        f"{where}.kind",
    )
    relation_layers = ()
    if kind == "bipartite-relation-layers":
        rows = _required(raw, "relation_layers", where)
        if not isinstance(rows, list) or not rows:
            raise TypeError(f"{where}.relation_layers must be a nonempty array")
        relation_layers = tuple(
            _integer_tuple(
                row,
                f"{where}.relation_layers[{index}]",
                minimum=0,
            )
            for index, row in enumerate(rows)
        )
        if any(len(row) != 2 for row in relation_layers):
            raise ValueError(f"{where}.relation_layers entries must have length two")
    elif "relation_layers" in raw:
        raise ValueError(f"{where}.relation_layers is only valid for relation layers")
    sides = tuple(
        _choice(side, {"left", "right"}, f"{where}.sides item")
        for side in _string_tuple(
            raw.get("sides", ["left", "right"]),
            f"{where}.sides",
        )
    )
    if not sides or len(set(sides)) != len(sides):
        raise ValueError(f"{where}.sides must be nonempty and distinct")
    return BoundProviderSpec(
        id=_identifier(_required(raw, "id", where), f"{where}.id"),
        kind=kind,
        role=_choice(
            _required(raw, "role", where),
            {"base", "cut"},
            f"{where}.role",
        ),
        provenance=_choice(
            _required(raw, "provenance", where),
            _PROVENANCE,
            f"{where}.provenance",
        ),
        field_scope=_string(
            _required(raw, "field_scope", where),
            f"{where}.field_scope",
        ),
        evidence=_string(
            _required(raw, "evidence", where),
            f"{where}.evidence",
        ),
        relation_layers=relation_layers,
        sides=sides,
    )


def _profile(raw: Mapping[str, Any]) -> ProfileSpec:
    _reject_unknown(
        raw,
        {
            "id",
            "label",
            "field",
            "global_dimension_bound",
            "cartan",
            "arrows",
            "layers",
            "terminal_degrees",
            "terminal_degree_scope",
            "terminal_degree_provenance",
            "terminal_degree_field_scope",
            "terminal_degree_evidence",
            "bounds",
            "bound_providers",
        },
        "profile",
    )
    profile_id = _identifier(_required(raw, "id", "profile"), "profile.id")
    where = f"profile {profile_id}"
    cartan = _matrix(_required(raw, "cartan", where), f"{where}.cartan")
    rank = len(cartan)
    arrows = _matrix(
        _required(raw, "arrows", where),
        f"{where}.arrows",
        size=rank,
    )
    raw_layers = _required(raw, "layers", where)
    if not isinstance(raw_layers, list) or not raw_layers:
        raise TypeError(f"{where}.layers must be a nonempty array")
    layers = tuple(
        _matrix(layer, f"{where}.layers[{index}]", size=rank)
        for index, layer in enumerate(raw_layers)
    )
    if layers[0] != _transpose(arrows):
        raise ValueError(f"{where} degree-one layer must transpose the arrows")
    reconstructed = tuple(
        tuple(
            int(target == source) + sum(layer[target][source] for layer in layers)
            for source in range(rank)
        )
        for target in range(rank)
    )
    if reconstructed != cartan:
        raise ValueError(f"{where} layers do not reconstruct its Cartan matrix")
    if _determinant(cartan) != -1:
        raise ValueError(f"{where} Cartan determinant must be -1")

    global_bound = _integer(
        _required(raw, "global_dimension_bound", where),
        f"{where}.global_dimension_bound",
        minimum=0,
    )
    raw_terminal = _required(raw, "terminal_degrees", where)
    if not isinstance(raw_terminal, list) or not raw_terminal:
        raise TypeError(f"{where}.terminal_degrees must be a nonempty array")
    terminal_degrees = tuple(
        _integer_tuple(row, f"{where}.terminal_degrees[{index}]", minimum=0)
        for index, row in enumerate(raw_terminal)
    )
    if any(len(row) != 2 * rank for row in terminal_degrees):
        raise ValueError(f"{where} terminal tuples must have 2*rank={2 * rank} entries")
    if any(degree > global_bound for row in terminal_degrees for degree in row):
        raise ValueError(f"{where} terminal degrees cannot exceed the global bound")
    if len(set(terminal_degrees)) != len(terminal_degrees):
        raise ValueError(f"{where} terminal tuples must be distinct")
    field = _string(_required(raw, "field", where), f"{where}.field")
    if field != "GF(2)":
        raise ValueError(f"{where} runner-v1 profiles must use field='GF(2)'")
    terminal_degree_scope = _choice(
        _required(raw, "terminal_degree_scope", where),
        {"listed-only", "exhaustive-for-profile"},
        f"{where}.terminal_degree_scope",
    )
    terminal_degree_provenance = _choice(
        _required(raw, "terminal_degree_provenance", where),
        _PROVENANCE,
        f"{where}.terminal_degree_provenance",
    )
    terminal_degree_field_scope = _string(
        _required(raw, "terminal_degree_field_scope", where),
        f"{where}.terminal_degree_field_scope",
    )
    terminal_degree_evidence = _string(
        _required(raw, "terminal_degree_evidence", where),
        f"{where}.terminal_degree_evidence",
    )
    if not field_scope_applies(terminal_degree_field_scope, field):
        raise ValueError(
            f"{where} terminal-degree scope {terminal_degree_field_scope!r} "
            f"does not apply to {field}"
        )

    bounds = tuple(
        _bound(row, profile_id) for row in _tables(raw.get("bounds"), f"{where}.bounds")
    )
    providers = tuple(
        _bound_provider(row, profile_id)
        for row in _tables(
            raw.get("bound_providers"),
            f"{where}.bound_providers",
        )
    )
    ids = [bound.id for bound in bounds] + [provider.id for provider in providers]
    if len(ids) != len(set(ids)):
        raise ValueError(f"{where} bound and provider ids must be distinct")
    for bound in bounds:
        if bound.simple >= rank or bound.vertex >= rank or bound.degree > global_bound:
            raise ValueError(f"{where} bound {bound.id} is outside the profile")
        if not field_scope_applies(bound.field_scope, field):
            raise ValueError(
                f"{where} bound {bound.id} scope {bound.field_scope!r} "
                f"does not apply to {field}"
            )
    for provider in providers:
        if provider.kind.startswith("rank-two") and rank != 2:
            raise ValueError(f"{where} provider {provider.id} requires rank two")
        if provider.kind == "bipartite-relation-layers" and rank != 2:
            raise ValueError(f"{where} provider {provider.id} requires rank two")
        if provider.kind == "bipartite-relation-layers" and provider.relation_layers[
            0
        ] != (0, 0):
            raise ValueError(
                f"{where} provider {provider.id} relation_layers start at "
                "degree one, which must contain no minimal relations"
            )
        if not field_scope_applies(provider.field_scope, field):
            raise ValueError(
                f"{where} provider {provider.id} scope "
                f"{provider.field_scope!r} does not apply to {field}"
            )

    return ProfileSpec(
        id=profile_id,
        label=_string(raw.get("label", profile_id), f"{where}.label"),
        field=field,
        global_dimension_bound=global_bound,
        cartan=cartan,
        arrows=arrows,
        layers=layers,
        terminal_degrees=terminal_degrees,
        terminal_degree_scope=terminal_degree_scope,
        terminal_degree_provenance=terminal_degree_provenance,
        terminal_degree_field_scope=terminal_degree_field_scope,
        terminal_degree_evidence=terminal_degree_evidence,
        bounds=bounds,
        bound_providers=providers,
    )


def _stage(raw: Mapping[str, Any], case_id: str, index: int) -> StageSpec:
    where = f"case {case_id} stage {index}"
    _reject_unknown(
        raw,
        {
            "id",
            "kind",
            "profile",
            "variant",
            "solver",
            "cross_check_solver",
            "projection_degrees",
            "projection_point_limit",
            "expected_projection_count",
            "adapter",
            "control",
            "prime",
            "bound",
            "expected",
        },
        where,
    )
    stage_id = _identifier(
        raw.get("id", f"stage-{index + 1}"),
        f"{where}.id",
    )
    kind = _choice(
        _required(raw, "kind", where),
        {"route1", "qpa-control", "replay-adapter"},
        f"{where}.kind",
    )
    if kind == "route1":
        route_allowed = {
            "id",
            "kind",
            "profile",
            "variant",
            "solver",
            "cross_check_solver",
            "projection_degrees",
            "projection_point_limit",
            "expected_projection_count",
        }
        _reject_unknown(raw, route_allowed, where)
        profile = _identifier(
            _required(raw, "profile", where),
            f"{where}.profile",
        )
        variant = _choice(
            _required(raw, "variant", where),
            {"projection", "direct", "lazy"},
            f"{where}.variant",
        )
        solver = _choice(
            raw.get("solver", "glpk"),
            {"glpk", "cbc"},
            f"{where}.solver",
        )
        if variant == "lazy" and solver != "glpk":
            raise ValueError(f"{where} lazy Route 1 requires GLPK witnesses")
        cross_check = raw.get("cross_check_solver")
        if cross_check is not None:
            cross_check = _choice(
                cross_check,
                {"cbc"},
                f"{where}.cross_check_solver",
            )
            if solver == cross_check:
                raise ValueError(f"{where} cross-check solver must be distinct")
        projection_degrees = _integer_tuple(
            raw.get("projection_degrees", []),
            f"{where}.projection_degrees",
            minimum=0,
        )
        if len(set(projection_degrees)) != len(projection_degrees):
            raise ValueError(f"{where} projection degrees must be distinct")
        point_limit = raw.get("projection_point_limit")
        if point_limit is not None:
            point_limit = _integer(
                point_limit,
                f"{where}.projection_point_limit",
                minimum=1,
            )
        expected_count = raw.get("expected_projection_count")
        if expected_count is not None:
            expected_count = _integer(
                expected_count,
                f"{where}.expected_projection_count",
                minimum=0,
            )
        projection_only = {
            "projection_degrees",
            "projection_point_limit",
            "expected_projection_count",
        }
        supplied_projection = projection_only & raw.keys()
        if variant != "projection" and supplied_projection:
            raise ValueError(
                f"{where} {variant} Route 1 does not accept: "
                + ", ".join(sorted(supplied_projection))
            )
        solver_only = {"solver", "cross_check_solver"} & raw.keys()
        if variant == "projection" and solver_only:
            raise ValueError(
                f"{where} projection Route 1 does not accept: "
                + ", ".join(sorted(solver_only))
            )
        return StageSpec(
            id=stage_id,
            kind=kind,
            profile=profile,
            variant=variant,
            solver=solver,
            cross_check_solver=cross_check,
            projection_degrees=projection_degrees,
            projection_point_limit=point_limit,
            expected_projection_count=expected_count,
        )

    forbidden = {
        "profile",
        "variant",
        "solver",
        "cross_check_solver",
        "projection_degrees",
        "projection_point_limit",
        "expected_projection_count",
    } & raw.keys()
    if forbidden:
        raise ValueError(f"{where} does not accept: {', '.join(sorted(forbidden))}")
    if kind == "replay-adapter":
        _reject_unknown(raw, {"id", "kind", "adapter"}, where)
        adapter = _choice(
            _required(raw, "adapter", where),
            _ADAPTERS,
            f"{where}.adapter",
        )
        return StageSpec(id=stage_id, kind=kind, adapter=adapter)

    _reject_unknown(
        raw,
        {"id", "kind", "control", "prime", "bound", "expected"},
        where,
    )
    control = _choice(
        _required(raw, "control", where),
        _CONTROLS,
        f"{where}.control",
    )
    prime = _integer(
        _required(raw, "prime", where),
        f"{where}.prime",
        minimum=2,
    )
    bound = _integer(
        _required(raw, "bound", where),
        f"{where}.bound",
        minimum=0,
    )
    expected = _choice(
        _required(raw, "expected", where),
        {"finite_within_bound", "exceeds_bound"},
        f"{where}.expected",
    )
    return StageSpec(
        id=stage_id,
        kind=kind,
        control=control,
        prime=prime,
        bound=bound,
        expected=expected,
    )


def _case(raw: Mapping[str, Any]) -> CaseSpec:
    _reject_unknown(raw, {"id", "description", "stages"}, "case")
    case_id = _identifier(_required(raw, "id", "case"), "case.id")
    stages = tuple(
        _stage(row, case_id, index)
        for index, row in enumerate(
            _tables(_required(raw, "stages", f"case {case_id}"), "stages")
        )
    )
    if not stages:
        raise ValueError(f"case {case_id} must have at least one stage")
    if len({stage.id for stage in stages}) != len(stages):
        raise ValueError(f"case {case_id} stage ids must be distinct")
    return CaseSpec(
        id=case_id,
        description=_string(
            raw.get("description", case_id),
            f"case {case_id}.description",
        ),
        stages=stages,
    )


def load_config(path: Path) -> RunnerConfig:
    """Load, normalize, and strictly validate one runner configuration."""

    with path.open("rb") as stream:
        raw = tomllib.load(stream)
    _reject_unknown(
        raw,
        {
            "schema_version",
            "mode",
            "run_name",
            "resources",
            "profiles",
            "cases",
        },
        "configuration",
    )
    schema_version = _integer(
        _required(raw, "schema_version", "configuration"),
        "schema_version",
        minimum=1,
    )
    if schema_version != 1:
        raise ValueError("only runner schema_version=1 is supported")
    mode = _choice(
        _required(raw, "mode", "configuration"),
        {"replay", "frontier"},
        "mode",
    )
    profiles = tuple(_profile(row) for row in _tables(raw.get("profiles"), "profiles"))
    if len({profile.id for profile in profiles}) != len(profiles):
        raise ValueError("profile ids must be distinct")
    cases = tuple(
        _case(row) for row in _tables(_required(raw, "cases", "configuration"), "cases")
    )
    if len({case.id for case in cases}) != len(cases):
        raise ValueError("case ids must be distinct")
    profile_ids = {profile.id for profile in profiles}
    for case in cases:
        for stage in case.stages:
            if stage.kind == "route1" and stage.profile not in profile_ids:
                raise ValueError(
                    f"case {case.id} references unknown profile {stage.profile}"
                )
            if mode == "frontier" and stage.kind != "route1":
                raise ValueError(
                    "frontier v1 accepts only built-in Route 1 stages; "
                    f"case {case.id} uses {stage.kind}"
                )
    return RunnerConfig(
        schema_version=schema_version,
        mode=mode,
        run_name=_identifier(
            _required(raw, "run_name", "configuration"),
            "run_name",
        ),
        resources=_resources(raw.get("resources", {})),
        profiles=profiles,
        cases=cases,
    )


def config_from_dict(raw: Mapping[str, Any]) -> RunnerConfig:
    """Reconstruct a normalized configuration passed to an isolated worker."""

    resources = ResourceSpec(**dict(_table(raw["resources"], "resources")))
    profiles = []
    for profile_raw in _tables(raw.get("profiles"), "profiles"):
        profile = dict(profile_raw)
        profile["cartan"] = tuple(tuple(row) for row in profile["cartan"])
        profile["arrows"] = tuple(tuple(row) for row in profile["arrows"])
        profile["layers"] = tuple(
            tuple(tuple(row) for row in layer) for layer in profile["layers"]
        )
        profile["terminal_degrees"] = tuple(
            tuple(row) for row in profile["terminal_degrees"]
        )
        profile["bounds"] = tuple(
            BettiBoundSpec(**dict(row)) for row in profile["bounds"]
        )
        providers = []
        for provider_raw in profile["bound_providers"]:
            provider = dict(provider_raw)
            provider["relation_layers"] = tuple(
                tuple(row) for row in provider["relation_layers"]
            )
            provider["sides"] = tuple(provider["sides"])
            providers.append(BoundProviderSpec(**provider))
        profile["bound_providers"] = tuple(providers)
        profiles.append(ProfileSpec(**profile))
    cases = []
    for case_raw in _tables(raw.get("cases"), "cases"):
        case = dict(case_raw)
        stages = []
        for stage_raw in case["stages"]:
            stage = dict(stage_raw)
            stage["projection_degrees"] = tuple(stage["projection_degrees"])
            stages.append(StageSpec(**stage))
        case["stages"] = tuple(stages)
        cases.append(CaseSpec(**case))
    return RunnerConfig(
        schema_version=int(raw["schema_version"]),
        mode=str(raw["mode"]),
        run_name=str(raw["run_name"]),
        resources=resources,
        profiles=tuple(profiles),
        cases=tuple(cases),
    )
