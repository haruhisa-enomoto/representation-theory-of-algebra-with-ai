"""Exact Cartan, arrow-state, and necessary radical-profile census."""

from __future__ import annotations

import time
from dataclasses import asdict, dataclass

from lib.cartan_rank_two.frontier import (
    Matrix2,
    canonical_cartan,
    canonical_rank_two_profile,
    canonical_rank_two_state,
    claim14_arrow_pairs,
    rank_two_cartans,
)
from lib.cartan_rank_two.layers import (
    iter_necessary_bipartite_layer_profiles,
)

from .models import CampaignLimits


ArrowPair = tuple[int, int]
SourceLayers = tuple[ArrowPair, ...]


def _trim_zero_tail(layers: SourceLayers) -> SourceLayers:
    answer = list(layers)
    while answer and answer[-1] == (0, 0):
        answer.pop()
    if not answer:
        raise RuntimeError("a profile lost its arrow layer")
    return tuple(answer)


@dataclass(frozen=True, order=True)
class RankTwoProfile:
    """One canonical necessary numerical profile."""

    id: str
    dimension: int
    state_index: int
    profile_index: int
    cartan: Matrix2
    arrows: ArrowPair
    layers: SourceLayers

    @property
    def radical_zero_degree(self) -> int:
        return len(self.layers) + 1

    def matrix_arrows(self):
        return ((0, self.arrows[0]), (self.arrows[1], 0))

    def matrix_layers(self):
        matrices = []
        for degree, pair in enumerate(self.layers, start=1):
            matrix = [[0, 0], [0, 0]]
            for source, dimension in enumerate(pair):
                matrix[(source + degree) % 2][source] = dimension
            matrices.append(tuple(tuple(row) for row in matrix))
        return tuple(matrices)

    def to_dict(self) -> dict[str, object]:
        return asdict(self)

    @classmethod
    def from_dict(cls, row: dict[str, object]) -> RankTwoProfile:
        return cls(
            id=str(row["id"]),
            dimension=int(row["dimension"]),
            state_index=int(row["state_index"]),
            profile_index=int(row["profile_index"]),
            cartan=tuple(
                tuple(map(int, values))
                for values in row["cartan"]  # type: ignore[union-attr]
            ),  # type: ignore[arg-type]
            arrows=tuple(map(int, row["arrows"])),  # type: ignore[arg-type]
            layers=tuple(
                tuple(map(int, values))
                for values in row["layers"]  # type: ignore[union-attr]
            ),
        )


def _states(dimension: int):
    labeled_cartans = rank_two_cartans(
        total_dimension=dimension,
        determinant=-1,
    )
    states = {
        canonical_rank_two_state(cartan, arrows)
        for cartan in labeled_cartans
        for arrows in claim14_arrow_pairs(cartan)
    }
    return labeled_cartans, tuple(sorted(states))


def census_dimension(
    dimension: int,
    *,
    limits: CampaignLimits,
) -> dict[str, object]:
    """Return an exact or explicitly capped Claim-10 numerical census."""

    started = time.perf_counter()
    labeled_cartans, states = _states(dimension)
    cartan_orbits = {canonical_cartan(cartan) for cartan in labeled_cartans}
    state_rows = []
    all_profiles: list[RankTwoProfile] = []
    complete = True

    for state_index, (cartan, arrows) in enumerate(states, start=1):
        state_started = time.perf_counter()
        canonical_profiles = set()
        raw_count = 0
        stop_reason = None
        stream = iter_necessary_bipartite_layer_profiles(
            diagonal_radical_dimensions=(
                cartan[0][0] - 1,
                cartan[1][1] - 1,
            ),
            off_diagonal_dimensions=(cartan[1][0], cartan[0][1]),
            arrow_counts=arrows,
            radical_cap=dimension - 1,
            required_nonzero_degrees=(4,),
        )
        for raw in stream:
            raw_count += 1
            normalized = canonical_rank_two_profile(
                cartan,
                arrows,
                _trim_zero_tail(raw.layers),
            )
            if normalized[:2] != (cartan, arrows):
                raise RuntimeError("a canonical profile escaped its canonical state")
            canonical_profiles.add(normalized)
            if (
                limits.profiles_per_state is not None
                and raw_count > limits.profiles_per_state
            ):
                stop_reason = f"profile cap {limits.profiles_per_state} exceeded"
                break
            if (
                limits.seconds_per_state is not None
                and time.perf_counter() - state_started >= limits.seconds_per_state
            ):
                stop_reason = f"state time cap {limits.seconds_per_state:g}s reached"
                break

        state_complete = stop_reason is None
        complete &= state_complete
        ordered = tuple(sorted(canonical_profiles))
        profile_rows = []
        for profile_index, (_cartan, _arrows, layers) in enumerate(
            ordered,
            start=1,
        ):
            profile = RankTwoProfile(
                id=(
                    f"D{dimension}-S{state_index:03d}-"
                    f"({arrows[0]},{arrows[1]})-P{profile_index}"
                ),
                dimension=dimension,
                state_index=state_index,
                profile_index=profile_index,
                cartan=cartan,
                arrows=arrows,
                layers=layers,
            )
            all_profiles.append(profile)
            profile_rows.append(profile.to_dict())
        state_rows.append(
            {
                "state_index": state_index,
                "cartan": cartan,
                "arrows": arrows,
                "complete": state_complete,
                "stop_reason": stop_reason,
                "raw_profiles_seen": raw_count,
                "canonical_profiles_seen": len(ordered),
                "seconds": time.perf_counter() - state_started,
                "profiles": profile_rows,
            }
        )

    return {
        "schema": "cartan-campaign-rank-two-census-v1",
        "dimension": dimension,
        "determinant": -1,
        "field_dependence": "none",
        "theory_scope": {
            "claim": "cartan-determinant-counterexample:14",
            "meaning": (
                "finite-global-dimension determinant-minus-one algebras are "
                "loopless, satisfy the eight arrow inequalities, and have "
                "a nonzero fourth radical layer"
            ),
        },
        "complete": complete,
        "counts": {
            "labeled_cartans": len(labeled_cartans),
            "cartan_orbits": len(cartan_orbits),
            "canonical_arrow_states": len(states),
            "canonical_profiles_seen": len(all_profiles),
            "incomplete_states": sum(not row["complete"] for row in state_rows),
        },
        "states": state_rows,
        "profiles": [profile.to_dict() for profile in all_profiles],
        "seconds": time.perf_counter() - started,
    }
