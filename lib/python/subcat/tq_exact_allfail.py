"""Exact all-fail trajectories for finite translation-quiver core models.

The recurrence uses integer vectors and stops only at a projective hit, at
death, or when the ordered pair of consecutive vectors repeats.  Repetition
is an exact certificate of a periodic nonterminating trajectory.  The
routine intentionally has no iteration cap and therefore is suitable only
when the caller proves or verifies that one of these outcomes occurs.
"""
from __future__ import annotations

from collections import defaultdict


def selected_orbit_arrows(model, bmask):
    """Return the arrows in the selected core-orbit bitmask."""
    return [
        arrow
        for index, orbit in enumerate(model["borbs"])
        if bmask >> index & 1
        for arrow in orbit
    ]


def _vector_key(vector):
    return tuple(sorted(vector.items()))


def exact_allfail_until_repeat(
    model, arrows, deleted, source, *, stop_on_complete_shadow=False
):
    """Compute one exact all-fail run.

    Return ``(outcome, shadow, step, period)``.  Outcomes are ``"exit"``,
    ``"death"``, and ``"cycle"``.  If ``stop_on_complete_shadow`` is true,
    ``"complete"`` is also possible: it certifies that no projective is
    selected and every selected nonprojective has already been touched, so
    the final shadow and non-exit status are known even if the vector
    trajectory later grows without repetition.  In the cyclic case,
    ``period`` is the exact repeated-state period; it is zero otherwise.

    This routine need not terminate for a genuinely nonperiodic unbounded
    trajectory.  Its callers must restrict to a scope in which termination
    or repeated-state closure is itself checked.
    """
    ncw = model["ncw"]
    z_index = {z: index for index, z in enumerate(model["Z"])}
    projective = sum(
        1 << vertex for vertex in range(ncw) if vertex not in model["tau"]
    )
    deleted_shadow = sum(
        1 << index
        for index, vertex in enumerate(model["Z"])
        if deleted >> vertex & 1
    )
    incoming = defaultdict(list)
    for start, end in arrows:
        if deleted >> start & 1 and deleted >> end & 1:
            incoming[end].append(start)
    guarded = {
        vertex: (
            model["tau"].get(vertex) is not None
            and deleted >> model["tau"][vertex] & 1
            and bool(incoming[vertex])
        )
        for vertex in range(ncw)
        if deleted >> vertex & 1
    }

    previous2 = {source: 1}
    touched = 1 << z_index[source]
    if (
        stop_on_complete_shadow
        and not (deleted & projective)
        and touched == deleted_shadow
    ):
        return "complete", touched, 0, 0
    previous1 = defaultdict(int)
    for vertex, coefficient in previous2.items():
        for predecessor in incoming[vertex]:
            previous1[predecessor] += coefficient
    for vertex in previous1:
        if projective >> vertex & 1:
            return "exit", touched, 1, 0
        touched |= 1 << z_index[vertex]
    if (
        stop_on_complete_shadow
        and not (deleted & projective)
        and touched == deleted_shadow
    ):
        return "complete", touched, 1, 0

    seen = {}
    step = 1
    while True:
        if not previous1:
            return "death", touched, step, 0
        state = (_vector_key(previous2), _vector_key(previous1))
        if state in seen:
            return "cycle", touched, step, step - seen[state]
        seen[state] = step

        current = defaultdict(int)
        for vertex, coefficient in previous1.items():
            for predecessor in incoming[vertex]:
                current[predecessor] += coefficient
        for vertex, coefficient in previous2.items():
            if coefficient and guarded.get(vertex):
                current[model["tau"][vertex]] -= coefficient
        current = {
            vertex: coefficient
            for vertex, coefficient in current.items()
            if coefficient > 0
        }
        step += 1
        for vertex in current:
            if projective >> vertex & 1:
                return "exit", touched, step, 0
            touched |= 1 << z_index[vertex]
        if (
            stop_on_complete_shadow
            and not (deleted & projective)
            and touched == deleted_shadow
        ):
            return "complete", touched, step, 0
        previous2, previous1 = dict(previous1), current


def minimal_shadow_profile(shadows):
    """Return the sorted inclusion-minimal antichain of shadow masks."""
    return tuple(
        sorted(
            shadow
            for shadow in set(shadows)
            if not any(
                other != shadow and other & shadow == other
                for other in shadows
            )
        )
    )
