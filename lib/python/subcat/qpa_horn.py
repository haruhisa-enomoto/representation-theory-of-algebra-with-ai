"""Fast `R_Q` / `R_S` from QPA-port data, via Horn rules and the Rust profiler.

`subcat.qpa_lattice.Closure.families()` enumerates all `2^|ind A|` subsets, which
caps usable algebras at about twelve indecomposables.  This module replaces that
with the pipeline the gentle and string censuses already use:

    QPA traces/rejects  ->  minimal Horn premises  ->  lib/rust/op_profile

`C` is quotient-closed exactly when it is closed under the Horn rules

    premise subset of C   ==>   target in C,

where the premises for a target `X` are the **minimal** sets `S` of
indecomposables with `X` a quotient of a direct sum of members of `S`.  Because
`t_S(X) = sum_{Y in S} t_Y(X)` is monotone in `S`, those minimal sets are found
by a subspace-state dynamic program over the candidate sources; submodule
closure is dual, with `r_S(X) = intersection_{Y in S} r_Y(X)`.

The closed-set profile is then computed by `lib/rust/op_profile` (the
`delete-layer-par` deletion algorithm by default), with a pure-Python
breadth-first fallback when the binary is absent.

Correctness is pinned against the brute-force lattice in `test_qpa_horn.py`,
including the peak-`A_3` fixture (24 quotient-closed subcategories, and 26 under
the wrong single-module criterion).
"""

from __future__ import annotations

import os
import subprocess
from collections import defaultdict, deque
from pathlib import Path

from subcat.qpa_lattice import Closure, intersect_spans, rref

__all__ = [
    "RUST_PROFILE_BIN",
    "fac_horn_rules",
    "sub_horn_rules",
    "profile_from_rules",
    "closed_family_from_rules",
    "profiles",
]

REPO_ROOT = Path(__file__).resolve().parents[3]
RUST_PROFILE_BIN = REPO_ROOT / "lib" / "rust" / "op_profile" / "target" / "release" / (
    "op_profile.exe" if os.name == "nt" else "op_profile")


# ------------------------------------------------------------------ antichains

def _antichain_add(masks: list[int], candidate: int) -> list[int]:
    """Insert `candidate` into a list of minimal masks, keeping it an antichain."""
    for existing in masks:
        if existing & ~candidate == 0:          # existing subset of candidate
            return masks
    return [m for m in masks if candidate & ~m != 0] + [candidate]


# --------------------------------------------------------- minimal Horn premises

def _minimal_premises(sources, start, join, accept, dominated) -> list[int]:
    """Minimal subsets of `sources` whose accumulated state is accepting.

    `sources` is a list of `(index, contribution)`.  `join(state, contribution)`
    accumulates, `accept(state)` recognizes success, and `dominated(state)` is a
    cheap "this state can never accept" test (unused states are still explored
    if it returns False).  States must be hashable and the join commutative and
    associative, so that a subset's state does not depend on the order of
    accumulation -- that is what makes the redundancy prune below sound.
    """
    states = {start: [0]}
    accepted: list[int] = []
    for index, contribution in sources:
        bit = 1 << index
        updates: dict[object, list[int]] = defaultdict(list)
        for state, masks in states.items():
            new_state = join(state, contribution)
            if new_state == state:
                # adding this source changes nothing here, so any set using it
                # from this state is non-minimal
                continue
            is_accept = accept(new_state)
            if not is_accept and dominated(new_state):
                continue
            for mask in masks:
                candidate = mask | bit
                if any(old & ~candidate == 0 for old in accepted):
                    continue
                if is_accept:
                    accepted = _antichain_add(accepted, candidate)
                else:
                    updates[new_state] = _antichain_add(updates[new_state], candidate)
        for state, masks in updates.items():
            current = states.setdefault(state, [])
            for mask in masks:
                current[:] = _antichain_add(current, mask)
    return sorted(accepted, key=lambda mask: (mask.bit_count(), mask))


def _canonical(rows_per_vertex, dims, p) -> tuple:
    return tuple(tuple(tuple(r) for r in rref(rows, dims[v], p))
                 for v, rows in enumerate(rows_per_vertex))


def fac_horn_rules(closure: Closure) -> list[list[int]]:
    """Minimal premise masks for `X in Fac(add C)`, one list per target."""
    p, n = closure.p, closure.n
    out = []
    for target in range(n):
        dims = closure.dims[target]
        full = tuple(len(rref([[1 if i == j else 0 for j in range(d)]
                               for i in range(d)], d, p)) for d in dims)
        sources = []
        for source in range(n):
            if source == target:
                continue
            block = closure.trace[source][target]
            if any(block[v] for v in range(len(dims))):
                sources.append((source, block))

        start = _canonical([[] for _ in dims], dims, p)

        def join(state, contribution, dims=dims):
            merged = [[list(r) for r in state[v]] + [list(r) for r in contribution[v]]
                      for v in range(len(dims))]
            return _canonical(merged, dims, p)

        def accept(state, full=full):
            return all(len(state[v]) == full[v] for v in range(len(full)))

        out.append(_minimal_premises(sources, start, join, accept,
                                     lambda state: False))
    return out


def sub_horn_rules(closure: Closure) -> list[list[int]]:
    """Minimal premise masks for `X in Sub(add C)`, one list per target."""
    p, n = closure.p, closure.n
    out = []
    for target in range(n):
        dims = closure.dims[target]
        identity = [[[1 if i == j else 0 for j in range(d)] for i in range(d)]
                    for d in dims]
        start = _canonical(identity, dims, p)
        sources = []
        for source in range(n):
            if source == target:
                continue
            block = closure.reject[source][target]
            state = _canonical(block, dims, p)
            if state != start:
                sources.append((source, state))

        def join(state, contribution, dims=dims):
            merged = [intersect_spans([list(r) for r in state[v]],
                                      [list(r) for r in contribution[v]],
                                      dims[v], p)
                      for v in range(len(dims))]
            return _canonical(merged, dims, p)

        def accept(state):
            return not any(state[v] for v in range(len(state)))

        out.append(_minimal_premises(sources, start, join, accept,
                                     lambda state: False))
    return out


# ------------------------------------------------------------------- profiling

def _encode(n: int, rules_by_target) -> str:
    rule_count = sum(len(premises) for premises in rules_by_target)
    if n <= 64:
        lines = [f"OP_PROFILE_V1 {n} {rule_count}"]
        for target, premises in enumerate(rules_by_target):
            lines.extend(f"{target} {premise}" for premise in premises)
    else:
        words = (n + 63) // 64
        lines = [f"OP_PROFILE_V2 {n} {rule_count} {words}"]
        mask64 = (1 << 64) - 1
        for target, premises in enumerate(rules_by_target):
            for premise in premises:
                parts = " ".join(str((premise >> (64 * w)) & mask64)
                                 for w in range(words))
                lines.append(f"{target} {parts}")
    return "\n".join(lines) + "\n"


def closed_family_from_rules(n: int, rules_by_target) -> set[int]:
    """All Horn-closed subsets, as bitmasks.  Pure Python; small `n` only."""
    rule_targets, rule_sizes = [], []
    rules_by_source = [[] for _ in range(n)]
    forced = []
    for target, premises in enumerate(rules_by_target):
        for premise in premises:
            if premise == 0:
                forced.append(target)
                continue
            index = len(rule_targets)
            rule_targets.append(target)
            rule_sizes.append(premise.bit_count())
            mask = premise
            while mask:
                low = mask & -mask
                rules_by_source[low.bit_length() - 1].append(index)
                mask ^= low

    def close(start: int) -> int:
        current = start
        counts = list(rule_sizes)
        queue = deque()
        for target in forced:
            if not current >> target & 1:
                current |= 1 << target
                queue.append(target)
        mask = current
        while mask:
            low = mask & -mask
            queue.append(low.bit_length() - 1)
            mask ^= low
        while queue:
            source = queue.popleft()
            for index in rules_by_source[source]:
                if counts[index] == 0:
                    continue
                counts[index] -= 1
                if counts[index]:
                    continue
                target = rule_targets[index]
                if not current >> target & 1:
                    current |= 1 << target
                    queue.append(target)
        return current

    bottom = close(0)
    family, stack = {bottom}, [bottom]
    while stack:
        current = stack.pop()
        for target in range(n):
            if current >> target & 1:
                continue
            nxt = close(current | 1 << target)
            if nxt not in family:
                family.add(nxt)
                stack.append(nxt)
    return family


def profile_from_rules(n: int, rules_by_target, *, algo: str = "delete-layer-par",
                       threads: int | None = None, timeout: float | None = None,
                       stats: bool = False, force_python: bool = False) -> list[int]:
    """Coefficient list of `sum_{C closed} q^{|C|}`."""
    if algo == "shannon":
        from subcat.horn_count import horn_rank_profile
        return horn_rank_profile(n, rules_by_target)
    if force_python or not RUST_PROFILE_BIN.exists():
        out = [0] * (n + 1)
        for mask in closed_family_from_rules(n, rules_by_target):
            out[mask.bit_count()] += 1
        return out

    env = os.environ.copy()
    env["OP_PROFILE_ALGO"] = algo
    if threads is not None:
        env["OP_PROFILE_THREADS"] = str(threads)
    if stats:
        env["OP_PROFILE_STATS"] = "1"
    completed = subprocess.run(
        [str(RUST_PROFILE_BIN)],
        input=_encode(n, rules_by_target),
        text=True, stdout=subprocess.PIPE,
        stderr=None if stats else subprocess.PIPE,
        env=env, timeout=timeout, check=False)
    if completed.returncode != 0:
        raise RuntimeError(
            f"op_profile failed ({completed.returncode}): "
            f"{(completed.stderr or '').strip()[:400]}")
    head, _, tail = completed.stdout.strip().partition(" ")
    if head != "PROFILE":
        raise RuntimeError(f"unexpected op_profile output: {completed.stdout[:200]!r}")
    return [int(value) for value in tail.split()]


def profiles(closure: Closure, **kwargs) -> tuple[list[int], list[int]]:
    """`(R_Q, R_S)` for the indecomposables `closure` was built on."""
    return (profile_from_rules(closure.n, fac_horn_rules(closure), **kwargs),
            profile_from_rules(closure.n, sub_horn_rules(closure), **kwargs))
