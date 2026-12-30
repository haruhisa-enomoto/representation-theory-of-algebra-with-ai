"""Typed configuration and result models for the Cartan runner."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Literal

RunMode = Literal["replay", "frontier"]
Outcome = Literal["closed", "candidate", "inconclusive", "error"]
StageDecision = Literal[
    "closed",
    "candidate",
    "continue",
    "inconclusive",
    "error",
]
RouteVariant = Literal["projection", "direct", "lazy"]
BoundRole = Literal["base", "cut"]
BoundProvenance = Literal[
    "profile-universal",
    "family-universal",
    "finite-field-cover",
]
ModuleSide = Literal["left", "right"]
Matrix = tuple[tuple[int, ...], ...]
LayerProfile = tuple[Matrix, ...]
TerminalDegreeScope = Literal["listed-only", "exhaustive-for-profile"]


def field_scope_applies(field_scope: str, field: str) -> bool:
    """Return whether a recorded scope applies to the configured field.

    Scope prose may continue after a comma, but its first component is a
    checked applicability label rather than merely descriptive metadata.
    """

    applicability = field_scope.partition(",")[0].strip()
    return applicability == "any field" or applicability == field


@dataclass(frozen=True)
class ResourceSpec:
    """Resource guards applied by the parent scheduler."""

    workers: int
    job_timeout_seconds: float
    memory_budget_gib: float
    per_job_memory_gib: float
    min_free_disk_gib: float
    poll_seconds: float
    stop_on_candidate: bool


@dataclass(frozen=True)
class BettiBoundSpec:
    """One certified Betti upper bound used by Route 1."""

    id: str
    role: BoundRole
    side: ModuleSide
    simple: int
    degree: int
    vertex: int
    upper: int
    provenance: BoundProvenance
    field_scope: str
    evidence: str


@dataclass(frozen=True)
class BoundProviderSpec:
    """A checked provider that expands to certified Betti bounds."""

    id: str
    kind: Literal[
        "rank-two-overlap-capacity",
        "bipartite-relation-layers",
    ]
    role: BoundRole
    provenance: BoundProvenance
    field_scope: str
    evidence: str
    relation_layers: tuple[tuple[int, int], ...] = ()
    sides: tuple[ModuleSide, ...] = ("left", "right")


@dataclass(frozen=True)
class ProfileSpec:
    """One exact radical-layer profile and its terminal-degree boxes."""

    id: str
    label: str
    field: str
    global_dimension_bound: int
    cartan: Matrix
    arrows: Matrix
    layers: LayerProfile
    terminal_degrees: tuple[tuple[int, ...], ...]
    terminal_degree_scope: TerminalDegreeScope
    terminal_degree_provenance: BoundProvenance
    terminal_degree_field_scope: str
    terminal_degree_evidence: str
    bounds: tuple[BettiBoundSpec, ...]
    bound_providers: tuple[BoundProviderSpec, ...]

    @property
    def rank(self) -> int:
        return len(self.cartan)


@dataclass(frozen=True)
class StageSpec:
    """One checked stage in a case pipeline."""

    id: str
    kind: Literal["route1", "qpa-control", "replay-adapter"]
    profile: str | None = None
    variant: RouteVariant | None = None
    solver: Literal["glpk", "cbc"] = "glpk"
    cross_check_solver: Literal["cbc"] | None = None
    projection_degrees: tuple[int, ...] = ()
    projection_point_limit: int | None = None
    expected_projection_count: int | None = None
    adapter: str | None = None
    control: str | None = None
    prime: int | None = None
    bound: int | None = None
    expected: str | None = None


@dataclass(frozen=True)
class CaseSpec:
    """A deterministic pipeline with one terminal mathematical outcome."""

    id: str
    description: str
    stages: tuple[StageSpec, ...]


@dataclass(frozen=True)
class RunnerConfig:
    """Complete normalized runner configuration."""

    schema_version: int
    mode: RunMode
    run_name: str
    resources: ResourceSpec
    profiles: tuple[ProfileSpec, ...]
    cases: tuple[CaseSpec, ...]

    def to_dict(self) -> dict[str, object]:
        """Return the complete JSON-serializable normalized configuration."""

        return asdict(self)

    def profile(self, profile_id: str) -> ProfileSpec:
        """Resolve a profile by its stable configuration identifier."""

        for profile in self.profiles:
            if profile.id == profile_id:
                return profile
        raise KeyError(profile_id)

    def case(self, case_id: str) -> CaseSpec:
        """Resolve a case by its stable configuration identifier."""

        for case in self.cases:
            if case.id == case_id:
                return case
        raise KeyError(case_id)
