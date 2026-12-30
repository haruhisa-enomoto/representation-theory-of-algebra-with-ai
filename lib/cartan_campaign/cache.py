"""Shared cross-request artifacts for the autonomous Cartan campaign."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

from lib.cartan_runner.state import atomic_write_json

from .census import RankTwoProfile
from .models import CampaignLimits


CACHE_SCHEMA = "cartan-campaign-shared-cache-v4"
PROFILE_RESULT_ADMISSION = "kinded-presentation-or-positive-route1-solver-work-v2"
PROFILE_RESULT_LAYOUT = "kind-suffixed-two-scope-v1"
PROFILE_RESULT_KIND_PRESENTATION = "presentation"
PROFILE_RESULT_KIND_ROUTE1_BOUND = "route1-bound"
PROFILE_RESULT_KINDS = (
    PROFILE_RESULT_KIND_PRESENTATION,
    PROFILE_RESULT_KIND_ROUTE1_BOUND,
)
PROFILE_RESULT_KIND_SCOPES = (
    (PROFILE_RESULT_KIND_PRESENTATION, "same-or-cross-bound"),
    (PROFILE_RESULT_KIND_ROUTE1_BOUND, "same-bound-only"),
)


def _number_slug(value: int | float | None) -> str:
    if value is None:
        return "u"
    return format(value, ".12g").replace(".", "p")


def _limit_slug(limits: CampaignLimits) -> str:
    """Return a readable collision-free namespace for operational limits."""

    return "-".join(
        (
            f"p{_number_slug(limits.profiles_per_state)}",
            f"t{_number_slug(limits.seconds_per_state)}",
            f"he{_number_slug(limits.homogeneous_extensions_per_stage)}",
            f"ho{_number_slug(limits.homogeneous_orbits_per_profile)}",
            f"tg{_number_slug(limits.target_aware_graph_rank_tests_per_stage)}",
            f"ta{_number_slug(limits.tail_assignments_per_orbit)}",
            f"ce{_number_slug(limits.census_tail_evaluations_per_orbit)}",
            f"fi{_number_slug(limits.flat_ideal_classes_per_profile)}",
            f"fa{_number_slug(limits.filtered_action_steps_per_profile)}",
            f"q{_number_slug(limits.qpa_representatives_per_profile)}",
        )
    )


def _artifact_name(profile_id: str) -> str:
    return "".join(
        character.lower() if character.isalnum() else "-" for character in profile_id
    ).strip("-")


def _profile_result_filename(profile_id: str, kind: str) -> str:
    if kind not in PROFILE_RESULT_KINDS:
        raise ValueError(f"unsupported shared-cache profile result kind: {kind}")
    return f"{_artifact_name(profile_id)}.{kind}.json"


def _read_json(path: Path) -> dict[str, object] | None:
    def reject_nonstandard_constant(value: str) -> None:
        raise ValueError(f"nonstandard JSON constant: {value}")

    def parse_finite_float(value: str) -> float:
        parsed = float(value)
        if not math.isfinite(parsed):
            raise ValueError(f"non-finite JSON number: {value}")
        return parsed

    try:
        value = json.loads(
            path.read_text(),
            parse_constant=reject_nonstandard_constant,
            parse_float=parse_finite_float,
        )
    except (OSError, ValueError, RecursionError):
        return None
    return value if isinstance(value, dict) else None


@dataclass(frozen=True)
class SharedCampaignCache:
    """Filesystem cache whose mathematical payloads are validated by the runner."""

    root: Path
    limits: CampaignLimits
    _profile_names: dict[tuple[int, int], set[str]] = field(
        default_factory=dict,
        init=False,
        repr=False,
        compare=False,
    )
    _profile_bounds: dict[str, set[int]] = field(
        default_factory=dict,
        init=False,
        repr=False,
        compare=False,
    )

    @property
    def namespace(self) -> Path:
        return self.root / f"limits-{_limit_slug(self.limits)}"

    @property
    def description(self) -> dict[str, object]:
        return {
            "enabled": True,
            "schema": CACHE_SCHEMA,
            "root": str(self.root),
            "namespace": str(self.namespace),
            "profile_result_admission": PROFILE_RESULT_ADMISSION,
            "profile_result_layout": PROFILE_RESULT_LAYOUT,
            "profile_result_kinds": dict(PROFILE_RESULT_KIND_SCOPES),
        }

    def initialize(self) -> None:
        """Record the literal namespace contract without hashing artifacts."""

        context = {
            "schema": CACHE_SCHEMA,
            "scope": {
                "field": "GF(2)",
                "simple_count": 2,
                "split_basic": True,
                "determinant": -1,
            },
            "limits": self.limits.to_dict(),
            "profile_result_admission": PROFILE_RESULT_ADMISSION,
            "profile_result_layout": PROFILE_RESULT_LAYOUT,
            "profile_result_kinds": dict(PROFILE_RESULT_KIND_SCOPES),
        }
        path = self.namespace / "context.json"
        if not path.exists():
            atomic_write_json(path, context)
            return
        existing = _read_json(path)
        try:
            compatible = existing == context
        except RecursionError:
            compatible = False
        if compatible:
            return
        raise ValueError(f"shared campaign cache context is incompatible: {path}")

    def census_path(self, dimension: int) -> Path:
        return self.namespace / "census" / f"dimension-{dimension}.json"

    def read_census(self, dimension: int) -> dict[str, object] | None:
        return _read_json(self.census_path(dimension))

    def write_census(self, dimension: int, payload: dict[str, object]) -> None:
        atomic_write_json(self.census_path(dimension), payload)

    def profile_result_path(
        self,
        global_dimension_bound: int,
        profile: RankTwoProfile,
        *,
        kind: str,
    ) -> Path:
        return (
            self.namespace
            / "profile-results"
            / f"g{global_dimension_bound}"
            / f"dimension-{profile.dimension}"
            / _profile_result_filename(profile.id, kind)
        )

    def read_exact_profile_result(
        self,
        global_dimension_bound: int,
        profile: RankTwoProfile,
    ) -> dict[str, object] | None:
        names = self._profile_result_names(
            global_dimension_bound,
            profile.dimension,
        )
        present_kinds = tuple(
            kind
            for kind in PROFILE_RESULT_KINDS
            if _profile_result_filename(profile.id, kind) in names
        )
        if len(present_kinds) != 1:
            return None
        other_kind = next(
            kind for kind in PROFILE_RESULT_KINDS if kind != present_kinds[0]
        )
        other_path = self.profile_result_path(
            global_dimension_bound,
            profile,
            kind=other_kind,
        )
        if other_path.name not in names and other_path.is_file():
            names.add(other_path.name)
            return None
        path = self.profile_result_path(
            global_dimension_bound,
            profile,
            kind=present_kinds[0],
        )
        return _read_json(path)

    def write_profile_result(
        self,
        global_dimension_bound: int,
        profile: RankTwoProfile,
        payload: dict[str, object],
        *,
        kind: str,
    ) -> None:
        path = self.profile_result_path(
            global_dimension_bound,
            profile,
            kind=kind,
        )
        atomic_write_json(path, payload)
        key = (global_dimension_bound, profile.dimension)
        cached_names = self._profile_names.get(key)
        if cached_names is not None:
            cached_names.add(path.name)
        cached_bounds = self._profile_bounds.get("profile-results")
        if cached_bounds is not None:
            cached_bounds.add(global_dimension_bound)

    def _profile_result_names(
        self,
        global_dimension_bound: int,
        dimension: int,
    ) -> set[str]:
        key = (global_dimension_bound, dimension)
        cached = self._profile_names.get(key)
        if cached is not None:
            return cached
        directory = (
            self.namespace
            / "profile-results"
            / f"g{global_dimension_bound}"
            / f"dimension-{dimension}"
        )
        try:
            names = {
                entry.name
                for entry in directory.iterdir()
                if entry.name.endswith(".json")
            }
        except OSError:
            names = set()
        self._profile_names[key] = names
        return names

    def _profile_result_bounds(self) -> set[int]:
        cached = self._profile_bounds.get("profile-results")
        if cached is not None:
            return cached
        root = self.namespace / "profile-results"
        bounds = set()
        try:
            entries = tuple(root.iterdir())
        except OSError:
            entries = ()
        for entry in entries:
            if not entry.name.startswith("g"):
                continue
            try:
                bounds.add(int(entry.name[1:]))
            except ValueError:
                continue
        self._profile_bounds["profile-results"] = bounds
        return bounds

    def prior_presentation_results(
        self,
        profile: RankTwoProfile,
        *,
        excluding_bound: int,
    ) -> tuple[tuple[int, dict[str, object]], ...]:
        """Load only the nearest unambiguous presentation at another bound."""

        presentation_name = _profile_result_filename(
            profile.id,
            PROFILE_RESULT_KIND_PRESENTATION,
        )
        route1_name = _profile_result_filename(
            profile.id,
            PROFILE_RESULT_KIND_ROUTE1_BOUND,
        )
        bounds = sorted(
            (
                bound
                for bound in self._profile_result_bounds()
                if bound != excluding_bound
            ),
            key=lambda bound: (
                bound > excluding_bound,
                abs(excluding_bound - bound),
                -bound,
            ),
        )
        for bound in bounds:
            names = self._profile_result_names(
                bound,
                profile.dimension,
            )
            if presentation_name not in names or route1_name in names:
                continue
            route1_path = self.profile_result_path(
                bound,
                profile,
                kind=PROFILE_RESULT_KIND_ROUTE1_BOUND,
            )
            if route1_path.is_file():
                names.add(route1_path.name)
                continue
            path = self.profile_result_path(
                bound,
                profile,
                kind=PROFILE_RESULT_KIND_PRESENTATION,
            )
            payload = _read_json(path)
            if payload is not None:
                return ((bound, payload),)
        return ()
