"""Two-sided self-injective dimension sieve for the Gorenstein symmetry hunt.

Conventions (see threads/gorenstein-symmetry-counterexample/LEDGER.md):
for a basic algebra `A`, `id(_A A)` equals the projective dimension of the
direct sum of all indecomposable injective right `A`-modules, and `id(A_A)`
is the same computation over `A^op`.  Both are computed by bounded minimal
syzygy iteration.  By Zaks's theorem the two dimensions are equal whenever
both are finite, so termination on exactly one side within a bound at least
the terminating value decides Gorenstein asymmetry modulo that theorem.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

import qpa


VerdictStatus = Literal["gorenstein", "counterexample_candidate", "undecided"]


@dataclass(frozen=True)
class BoundedPd:
    """Outcome of a bounded minimal-syzygy projective-dimension run."""

    value: int | None
    steps: tuple[tuple[int, ...], ...]
    stop_reason: Literal["terminated", "bound", "dimension_cap"]

    @property
    def refuted_through(self) -> int:
        """Steps whose syzygies are all witnessed nonprojective."""

        return len(self.steps) if self.value is None else self.value - 1

    def to_dict(self) -> dict[str, object]:
        return {
            "value": self.value,
            "stop_reason": self.stop_reason,
            "syzygy_dimension_vectors": [list(row) for row in self.steps],
        }


def bounded_pd_by_syzygy_termination(
    module: Any,
    bound: int,
    *,
    dimension_cap: int | None = None,
) -> BoundedPd:
    """Return the exact projective dimension if it is at most ``bound``.

    Iterates minimal first syzygies.  ``value`` is ``None`` when no syzygy
    through the explored steps is projective; the explored step count is
    then ``len(steps)`` and each explored syzygy is a nonprojectivity
    witness.  ``dimension_cap`` stops the run early once a syzygy exceeds
    the cap, with ``stop_reason`` recording why the run stopped.
    """

    if bound < 0:
        raise ValueError("the syzygy bound must be nonnegative")
    if module.is_projective:
        return BoundedPd(0, (), "terminated")
    steps: list[tuple[int, ...]] = []
    current = module
    for _step in range(1, bound + 1):
        current = current.first_syzygy()
        vector = tuple(int(value) for value in current.dimension_vector)
        steps.append(vector)
        if current.is_zero or current.is_projective:
            return BoundedPd(len(steps), tuple(steps), "terminated")
        if dimension_cap is not None and sum(vector) > dimension_cap:
            return BoundedPd(None, tuple(steps), "dimension_cap")
    return BoundedPd(None, tuple(steps), "bound")


def dual_regular_module(algebra: Any) -> Any:
    """Direct sum of all indecomposable injective right modules.

    For a basic algebra this is `D(A)` as a right module, whose projective
    dimension is the opposite-side self-injective dimension `id(_A A)`.
    """

    injectives = algebra.indecomposable_injectives()
    if not injectives:
        raise RuntimeError("QPA returned no indecomposable injectives")
    return qpa.MatrixModule.direct_sum(injectives)


@dataclass(frozen=True)
class GorensteinSymmetryVerdict:
    """Two-sided outcome for one algebra at one syzygy bound."""

    status: VerdictStatus
    bound: int
    left_id: int | None
    right_id: int | None
    left_run: BoundedPd
    right_run: BoundedPd

    @property
    def finite_side(self) -> Literal["left", "right"] | None:
        if self.status != "counterexample_candidate":
            return None
        return "left" if self.left_id is not None else "right"

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "bound": self.bound,
            "left_selfinjective_dimension": self.left_id,
            "right_selfinjective_dimension": self.right_id,
            "finite_side": self.finite_side,
            "left_run": self.left_run.to_dict(),
            "right_run": self.right_run.to_dict(),
        }


def gorenstein_symmetry_verdict(
    algebra: Any,
    *,
    bound: int,
    dimension_cap: int | None = None,
    opposite_algebra: Any | None = None,
) -> GorensteinSymmetryVerdict:
    """Classify one algebra: Gorenstein, candidate, or undecided at bound.

    ``left_id`` is `id(_A A)` and ``right_id`` is `id(A_A)`.  Termination on
    both sides with different values would contradict Zaks's theorem and
    raises instead of returning.  A candidate verdict additionally requires
    the nonterminating side to have witnessed at least as many nonprojective
    syzygy steps as the terminating value, so that the Zaks decision applies
    even when a dimension cap stopped the run early.
    """

    opposite = (
        opposite_algebra if opposite_algebra is not None else algebra.opposite()
    )
    left_run = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra), bound, dimension_cap=dimension_cap
    )
    right_run = bounded_pd_by_syzygy_termination(
        dual_regular_module(opposite), bound, dimension_cap=dimension_cap
    )
    left_id, right_id = left_run.value, right_run.value
    if left_id is not None and right_id is not None:
        if left_id != right_id:
            raise RuntimeError(
                "both self-injective dimensions terminated with different "
                f"values {left_id} and {right_id}; this contradicts Zaks's "
                "theorem and indicates an engine or encoding error"
            )
        status: VerdictStatus = "gorenstein"
    elif left_id is None and right_id is None:
        status = "undecided"
    else:
        finite_value = left_id if left_id is not None else right_id
        witnessed = (
            right_run.refuted_through
            if left_id is not None
            else left_run.refuted_through
        )
        assert finite_value is not None
        status = (
            "counterexample_candidate"
            if witnessed >= finite_value
            else "undecided"
        )
    return GorensteinSymmetryVerdict(
        status=status,
        bound=bound,
        left_id=left_id,
        right_id=right_id,
        left_run=left_run,
        right_run=right_run,
    )


@dataclass(frozen=True)
class CandidateRecheck:
    """Independent recomputation for a flagged candidate."""

    finite_side: Literal["left", "right"]
    finite_value: int
    finite_side_nth_syzygy_projective: bool
    infinite_side_nth_syzygy_projective: bool
    infinite_side_survives_extra_depth: bool
    extra_depth: int

    @property
    def confirmed(self) -> bool:
        return (
            self.finite_side_nth_syzygy_projective
            and not self.infinite_side_nth_syzygy_projective
            and self.infinite_side_survives_extra_depth
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "finite_side": self.finite_side,
            "finite_value": self.finite_value,
            "finite_side_nth_syzygy_projective": (
                self.finite_side_nth_syzygy_projective
            ),
            "infinite_side_nth_syzygy_projective": (
                self.infinite_side_nth_syzygy_projective
            ),
            "infinite_side_survives_extra_depth": (
                self.infinite_side_survives_extra_depth
            ),
            "extra_depth": self.extra_depth,
            "confirmed": self.confirmed,
        }


def recheck_candidate(
    algebra: Any,
    verdict: GorensteinSymmetryVerdict,
    *,
    extra_depth: int,
    opposite_algebra: Any | None = None,
) -> CandidateRecheck:
    """Recompute a candidate through ``nth_syzygy`` instead of iteration.

    Checks that the finite side's ``n``-th minimal syzygy is projective, that
    the other side's is not (the Zaks witness), and that the other side still
    fails to terminate within ``n + extra_depth`` steps.
    """

    if verdict.status != "counterexample_candidate":
        raise ValueError("recheck_candidate expects a candidate verdict")
    opposite = (
        opposite_algebra if opposite_algebra is not None else algebra.opposite()
    )
    side = verdict.finite_side
    finite_value = verdict.left_id if side == "left" else verdict.right_id
    assert finite_value is not None
    finite_module = dual_regular_module(
        algebra if side == "left" else opposite
    )
    infinite_module = dual_regular_module(
        opposite if side == "left" else algebra
    )
    finite_ok = (
        finite_module.is_projective
        if finite_value == 0
        else finite_module.nth_syzygy(finite_value).is_projective
    )
    infinite_nth = (
        infinite_module if finite_value == 0
        else infinite_module.nth_syzygy(finite_value)
    )
    deep_run = bounded_pd_by_syzygy_termination(
        infinite_module, finite_value + extra_depth
    )
    return CandidateRecheck(
        finite_side=side,
        finite_value=finite_value,
        finite_side_nth_syzygy_projective=bool(finite_ok),
        infinite_side_nth_syzygy_projective=bool(infinite_nth.is_projective),
        infinite_side_survives_extra_depth=deep_run.value is None,
        extra_depth=extra_depth,
    )
