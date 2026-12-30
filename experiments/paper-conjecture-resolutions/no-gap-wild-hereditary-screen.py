#!/usr/bin/env python3
"""Exact and bounded MGS length screens for the wild-hereditary no-gap campaign.

For an acyclic quiver Q, Igusa--Zhou show that every maximal green sequence
of Q is a maximal green sequence of the quiver Q0 obtained by deleting every
pair of vertices joined by multiple arrows.  When Q0 is mutation-finite, the
product recursion below is therefore an exact enumeration: it follows green
mutations for Q and Q0 simultaneously and accepts precisely states that are
red for both.

Exchange matrices use b_ij = #(i -> j) - #(j -> i).  C-vectors are columns.
Only green mutations are performed, so the usual C-matrix mutation formula
does not need a separate sign branch.
"""

from __future__ import annotations

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import sys
import time
import random
from typing import Iterable


Matrix = tuple[tuple[int, ...], ...]
Seed = tuple[Matrix, Matrix]


def matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    return tuple(tuple(row) for row in rows)


def exchange_matrix(n: int, arrows: Iterable[tuple[int, int, int]]) -> Matrix:
    rows = [[0] * n for _ in range(n)]
    for source, target, multiplicity in arrows:
        assert source != target and multiplicity > 0
        rows[source][target] += multiplicity
        rows[target][source] -= multiplicity
    return matrix(rows)


def initial_seed(exchange: Matrix) -> Seed:
    n = len(exchange)
    c_matrix = matrix(
        [int(i == j) for j in range(n)]
        for i in range(n)
    )
    return exchange, c_matrix


def column(c_matrix: Matrix, k: int) -> tuple[int, ...]:
    return tuple(row[k] for row in c_matrix)


def is_green(c_matrix: Matrix, k: int) -> bool:
    return all(entry >= 0 for entry in column(c_matrix, k))


def is_red(c_matrix: Matrix, k: int) -> bool:
    return all(entry <= 0 for entry in column(c_matrix, k))


def all_red(seed: Seed) -> bool:
    return all(is_red(seed[1], k) for k in range(len(seed[0])))


def mutate(seed: Seed, k: int) -> Seed:
    exchange, c_matrix = seed
    n = len(exchange)
    assert is_green(c_matrix, k)

    new_exchange = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == k or j == k:
                new_exchange[i][j] = -exchange[i][j]
            else:
                new_exchange[i][j] = (
                    exchange[i][j]
                    + max(exchange[i][k], 0) * max(exchange[k][j], 0)
                    - max(-exchange[i][k], 0) * max(-exchange[k][j], 0)
                )

    pivot = column(c_matrix, k)
    new_c = [list(row) for row in c_matrix]
    for j in range(n):
        if j == k:
            for i in range(n):
                new_c[i][j] = -pivot[i]
        else:
            coefficient = max(exchange[k][j], 0)
            for i in range(n):
                new_c[i][j] = c_matrix[i][j] + coefficient * pivot[i]

    return matrix(new_exchange), matrix(new_c)


def mutate_signed(seed: Seed, k: int) -> Seed:
    """Mutate at a sign-coherent column of either sign."""

    exchange, c_matrix = seed
    pivot = column(c_matrix, k)
    if all(entry >= 0 for entry in pivot):
        return mutate(seed, k)
    assert all(entry <= 0 for entry in pivot)

    n = len(exchange)
    new_exchange = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == k or j == k:
                new_exchange[i][j] = -exchange[i][j]
            else:
                new_exchange[i][j] = (
                    exchange[i][j]
                    + max(exchange[i][k], 0) * max(exchange[k][j], 0)
                    - max(-exchange[i][k], 0) * max(-exchange[k][j], 0)
                )

    new_c = [list(row) for row in c_matrix]
    for j in range(n):
        if j == k:
            for i in range(n):
                new_c[i][j] = -pivot[i]
        else:
            coefficient = max(-exchange[k][j], 0)
            for i in range(n):
                new_c[i][j] = c_matrix[i][j] + coefficient * pivot[i]
    return matrix(new_exchange), matrix(new_c)


def spectrum(reduced_exchange: Matrix, actual_exchange: Matrix) -> Counter[int]:
    """Count all actual-Q MGS by length, exactly when reduction is finite."""

    reduced_initial = initial_seed(reduced_exchange)
    actual_initial = initial_seed(actual_exchange)
    n = len(actual_exchange)

    @lru_cache(maxsize=None)
    def suffix_counts(reduced_seed: Seed, actual_seed: Seed) -> tuple[tuple[int, int], ...]:
        # Igusa--Zhou Theorem 3.12 says that an actual-Q MGS has exactly the
        # same C-matrix sequence as its reduced-Q MGS.  Therefore a prefix at
        # which the C-matrices differ cannot extend to an actual-Q MGS.
        if reduced_seed[1] != actual_seed[1]:
            return ()
        if all_red(reduced_seed):
            return ((0, 1),)

        result: Counter[int] = Counter()
        for k in range(n):
            if is_green(reduced_seed[1], k):
                child = suffix_counts(mutate(reduced_seed, k), mutate(actual_seed, k))
                for child_length, count in child:
                    result[child_length + 1] += count
        return tuple(sorted(result.items()))

    return Counter(dict(suffix_counts(reduced_initial, actual_initial)))


def determinant(square: Matrix) -> int:
    """Exact determinant by fraction-free elimination."""

    n = len(square)
    if n == 0:
        return 1
    work = [list(row) for row in square]
    sign = 1
    previous = 1
    for k in range(n - 1):
        if work[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if work[i][k]), None)
            if swap is None:
                return 0
            work[k], work[swap] = work[swap], work[k]
            sign *= -1
        pivot = work[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                work[i][j] = (work[i][j] * pivot - work[i][k] * work[k][j]) // previous
        previous = pivot
    return sign * work[-1][-1]


def principal_submatrix(square: Matrix, vertices: tuple[int, ...]) -> Matrix:
    return matrix([square[i][j] for j in vertices] for i in vertices)


def symmetric_cartan(exchange: Matrix) -> Matrix:
    n = len(exchange)
    return matrix(
        [2 if i == j else -abs(exchange[i][j]) for j in range(n)]
        for i in range(n)
    )


def is_positive_definite(square: Matrix) -> bool:
    return all(
        determinant(principal_submatrix(square, tuple(range(k)))) > 0
        for k in range(1, len(square) + 1)
    )


def is_positive_semidefinite(square: Matrix) -> bool:
    vertices = range(len(square))
    return all(
        determinant(principal_submatrix(square, subset)) >= 0
        for size in range(1, len(square) + 1)
        for subset in combinations(vertices, size)
    )


def representation_type(exchange: Matrix) -> str:
    cartan = symmetric_cartan(exchange)
    if is_positive_definite(cartan):
        return "finite"
    if is_positive_semidefinite(cartan):
        return "affine"
    return "wild"


def connected(exchange: Matrix) -> bool:
    n = len(exchange)
    seen = {0}
    frontier = [0]
    while frontier:
        i = frontier.pop()
        for j in range(n):
            if exchange[i][j] and j not in seen:
                seen.add(j)
                frontier.append(j)
    return len(seen) == n


def delete_multiple_edges(exchange: Matrix) -> Matrix:
    return matrix(
        [entry if abs(entry) <= 1 else 0 for entry in row]
        for row in exchange
    )


def has_gap(length_counts: Counter[int]) -> bool:
    lengths = sorted(length_counts)
    return bool(lengths) and lengths != list(range(lengths[0], lengths[-1] + 1))


def bounded_witnesses(exchange: Matrix, max_length: int) -> dict[int, tuple[int, ...]]:
    """Exactly find one MGS word at every length up to ``max_length``."""

    layers: dict[Seed, tuple[int, ...]] = {initial_seed(exchange): ()}
    witnesses: dict[int, tuple[int, ...]] = {}
    for length in range(max_length + 1):
        next_layer: dict[Seed, tuple[int, ...]] = {}
        for seed, word in layers.items():
            if all_red(seed):
                witnesses.setdefault(length, word)
                continue
            if length == max_length:
                continue
            for k in range(len(exchange)):
                if is_green(seed[1], k):
                    child = mutate(seed, k)
                    next_layer.setdefault(child, word + (k,))
        layers = next_layer
    return witnesses


def ordered_simple_quivers(n: int):
    pairs = list(combinations(range(n), 2))
    for presences in product(range(2), repeat=len(pairs)):
        arrows = [
            (source, target, 1)
            for (source, target), present in zip(pairs, presences, strict=True)
            if present
        ]
        exchange = exchange_matrix(n, arrows)
        if connected(exchange):
            yield exchange, tuple(arrows)


def exhaustive_bounded_simple_screen(n: int, max_length: int) -> None:
    screened = 0
    wild = 0
    for exchange, arrows in ordered_simple_quivers(n):
        screened += 1
        if representation_type(exchange) != "wild":
            continue
        wild += 1
        if wild % 25 == 0:
            print(f"simple rank {n}: progress wild={wild}", flush=True)
        witnesses = bounded_witnesses(exchange, max_length)
        lengths = sorted(witnesses)
        if n <= 4:
            print(f"simple detail arrows={arrows} lengths={lengths}")
        for missing in range(lengths[0], lengths[-1] + 1):
            if missing not in witnesses:
                print(
                    "BOUNDED GAP",
                    f"rank={n}",
                    f"max_length={max_length}",
                    f"arrows={arrows}",
                    f"lengths={lengths}",
                    f"witnesses={witnesses}",
                )
                return
    print(
        f"simple rank {n}: connected={screened}, wild={wild}, "
        f"no gaps through length {max_length}"
    )


def exhaustive_bounded_weighted_screen(
    n: int, max_length: int, max_multiplicity: int
) -> None:
    pairs = list(combinations(range(n), 2))
    screened = 0
    for multiplicities in product(range(max_multiplicity + 1), repeat=len(pairs)):
        arrows = tuple(
            (source, target, multiplicity)
            for (source, target), multiplicity in zip(
                pairs, multiplicities, strict=True
            )
            if multiplicity
        )
        exchange = exchange_matrix(n, arrows)
        if not connected(exchange) or representation_type(exchange) != "wild":
            continue
        screened += 1
        if screened % 50 == 0:
            print(f"weighted rank {n}: progress wild={screened}", flush=True)
        witnesses = bounded_witnesses(exchange, max_length)
        lengths = sorted(witnesses)
        for missing in range(lengths[0], lengths[-1] + 1):
            if missing not in witnesses:
                print(
                    "BOUNDED GAP",
                    f"rank={n}",
                    f"max_multiplicity={max_multiplicity}",
                    f"max_length={max_length}",
                    f"arrows={arrows}",
                    f"lengths={lengths}",
                    f"witnesses={witnesses}",
                )
                return
    print(
        f"weighted rank {n}: wild={screened}, multiplicities=0..{max_multiplicity}, "
        f"no gaps through length {max_length}"
    )


def random_late_simple_search(
    n: int, trials_per_quiver: int, max_steps: int, late_threshold: int
) -> None:
    rng = random.Random(20260813)
    for exchange, arrows in ordered_simple_quivers(n):
        if representation_type(exchange) != "wild":
            continue
        longest_terminal: tuple[int, ...] = ()
        longest_prefix: tuple[int, ...] = ()
        for _ in range(trials_per_quiver):
            seed = initial_seed(exchange)
            word: tuple[int, ...] = ()
            for _step in range(max_steps):
                if all_red(seed):
                    if len(word) > len(longest_terminal):
                        longest_terminal = word
                    if len(word) > late_threshold:
                        print(
                            "LATE MGS",
                            f"arrows={arrows}",
                            f"length={len(word)}",
                            f"word={word}",
                        )
                        return
                    break
                green = [k for k in range(n) if is_green(seed[1], k)]
                if not green:
                    break
                k = rng.choice(green)
                seed = mutate(seed, k)
                word += (k,)
            if len(word) > len(longest_prefix):
                longest_prefix = word
        print(
            f"random arrows={arrows} terminal={len(longest_terminal)} "
            f"prefix={len(longest_prefix)}"
        )
    print("random search found no late MGS")


def terminal_seeds(exchange: Matrix, max_length: int) -> set[Seed]:
    layers = {initial_seed(exchange)}
    terminals: set[Seed] = set()
    for length in range(max_length + 1):
        next_layer: set[Seed] = set()
        for seed in layers:
            if all_red(seed):
                terminals.add(seed)
                continue
            if length == max_length:
                continue
            for k in range(len(exchange)):
                if is_green(seed[1], k):
                    next_layer.add(mutate(seed, k))
        layers = next_layer
    return terminals


def backward_basin(terminals: set[Seed], max_depth: int) -> dict[Seed, tuple[int, ...]]:
    basin = {seed: () for seed in terminals}
    frontier = set(terminals)
    for depth in range(1, max_depth + 1):
        next_frontier: set[Seed] = set()
        for child in frontier:
            for k in range(len(child[0])):
                if not is_red(child[1], k):
                    continue
                parent = mutate_signed(child, k)
                assert is_green(parent[1], k)
                if mutate(parent, k) != child:
                    raise RuntimeError("signed mutation failed involution check")
                if parent not in basin:
                    basin[parent] = (k,) + basin[child]
                    next_frontier.add(parent)
        frontier = next_frontier
        print(
            f"backward depth={depth} frontier={len(frontier)} basin={len(basin)}",
            flush=True,
        )
    return basin


def random_basin_search(
    exchange: Matrix,
    forward_trials: int,
    max_steps: int,
    minimum_length: int,
    terminal_depth: int,
    backward_depth: int,
) -> None:
    terminals = terminal_seeds(exchange, terminal_depth)
    print(f"terminal seeds={len(terminals)}", flush=True)
    basin = backward_basin(terminals, backward_depth)
    rng = random.Random(20260813)
    for trial in range(1, forward_trials + 1):
        seed = initial_seed(exchange)
        word: tuple[int, ...] = ()
        for _step in range(max_steps):
            if len(word) >= minimum_length and seed in basin:
                suffix = basin[seed]
                print(
                    "LATE BASIN MGS",
                    f"length={len(word)+len(suffix)}",
                    f"prefix={word}",
                    f"suffix={suffix}",
                )
                return
            green = [k for k in range(len(exchange)) if is_green(seed[1], k)]
            if not green or all_red(seed):
                break
            k = rng.choice(green)
            seed = mutate(seed, k)
            word += (k,)
        if trial % 1000 == 0:
            print(f"basin trials={trial}", flush=True)
    print("random basin search found no late MGS")


def ordered_acyclic_quivers(n: int, max_multiplicity: int = 2):
    pairs = list(combinations(range(n), 2))
    for multiplicities in product(range(max_multiplicity + 1), repeat=len(pairs)):
        if max(multiplicities, default=0) < 2:
            continue
        arrows = [
            (source, target, multiplicity)
            for (source, target), multiplicity in zip(pairs, multiplicities, strict=True)
            if multiplicity
        ]
        exchange = exchange_matrix(n, arrows)
        if connected(exchange):
            yield exchange, tuple(arrows)


def exhaustive_multiple_edge_screen(n: int) -> None:
    started = time.monotonic()
    screened = 0
    wild = 0
    gaps: list[tuple[tuple[tuple[int, int, int], ...], Counter[int]]] = []
    spectra: Counter[tuple[int, ...]] = Counter()
    for actual, arrows in ordered_acyclic_quivers(n):
        reduced = delete_multiple_edges(actual)
        if representation_type(reduced) != "finite":
            continue
        screened += 1
        if screened % 1000 == 0:
            print(
                f"rank {n}: progress screened={screened}, elapsed={time.monotonic()-started:.1f}s",
                flush=True,
            )
        if representation_type(actual) == "wild":
            wild += 1
        length_counts = spectrum(reduced, actual)
        spectra[tuple(sorted(length_counts))] += 1
        if has_gap(length_counts):
            gaps.append((arrows, length_counts))
            print("GAP", arrows, dict(sorted(length_counts.items())))
    print(
        f"rank {n}: screened={screened}, wild={wild}, gaps={len(gaps)}, "
        f"length supports={dict(sorted(spectra.items()))}"
    )


def screen_fixed_reduction(n: int, single_arrows: tuple[tuple[int, int, int], ...]) -> None:
    reduced = exchange_matrix(n, single_arrows)
    assert representation_type(reduced) == "finite"
    single_pairs = {(i, j) for i, j, _ in single_arrows}
    available = [pair for pair in combinations(range(n), 2) if pair not in single_pairs]
    spectra: Counter[tuple[int, ...]] = Counter()
    started = time.monotonic()
    for number, bits in enumerate(product((0, 1), repeat=len(available)), start=1):
        multiple_arrows = tuple(
            (i, j, 2)
            for (i, j), bit in zip(available, bits, strict=True)
            if bit
        )
        if not multiple_arrows:
            continue
        actual = exchange_matrix(n, single_arrows + multiple_arrows)
        counts = spectrum(reduced, actual)
        spectra[tuple(sorted(counts))] += 1
        if has_gap(counts):
            print("GAP", single_arrows + multiple_arrows, dict(sorted(counts.items())))
            return
        if number % 100 == 0:
            print(
                f"fixed rank {n}: progress={number}/{2**len(available)}, "
                f"elapsed={time.monotonic()-started:.1f}s",
                flush=True,
            )
    print(
        f"fixed rank {n}: single={single_arrows}, gaps=0, "
        f"length supports={dict(sorted(spectra.items()))}"
    )


def screen_fixed_reduction_sparse(
    n: int,
    single_arrows: tuple[tuple[int, int, int], ...],
    maximum_multiple_edges: int,
) -> None:
    reduced = exchange_matrix(n, single_arrows)
    assert representation_type(reduced) == "finite"
    single_pairs = {(i, j) for i, j, _ in single_arrows}
    available = [pair for pair in combinations(range(n), 2) if pair not in single_pairs]
    total = sum(
        1
        for size in range(1, maximum_multiple_edges + 1)
        for _ in combinations(available, size)
    )
    spectra: Counter[tuple[int, ...]] = Counter()
    started = time.monotonic()
    number = 0
    for size in range(1, maximum_multiple_edges + 1):
        for chosen in combinations(available, size):
            number += 1
            multiple_arrows = tuple((i, j, 2) for i, j in chosen)
            actual = exchange_matrix(n, single_arrows + multiple_arrows)
            counts = spectrum(reduced, actual)
            spectra[tuple(sorted(counts))] += 1
            if has_gap(counts):
                print("GAP", single_arrows + multiple_arrows, dict(sorted(counts.items())))
                return
            if number % 50 == 0:
                print(
                    f"sparse rank {n}: progress={number}/{total}, "
                    f"elapsed={time.monotonic()-started:.1f}s",
                    flush=True,
                )
    print(
        f"sparse rank {n}: single={single_arrows}, max_multiple={maximum_multiple_edges}, "
        f"gaps=0, length supports={dict(sorted(spectra.items()))}"
    )


def exchange_from_initial_and_c(initial_exchange: Matrix, c_matrix: Matrix) -> Matrix:
    """Recover the current exchange matrix as ``C^T B_0 C``.

    This is the skew-symmetric tropical-duality identity.  It allows us to
    follow, along a seed of a multiple-edge-free quiver, the exchange matrix
    obtained by adding one fixed multiple edge without carrying a second seed
    through every path.
    """

    n = len(initial_exchange)
    return matrix(
        [
            sum(
                c_matrix[a][i] * initial_exchange[a][b] * c_matrix[b][j]
                for a in range(n)
                for b in range(n)
            )
            for j in range(n)
        ]
        for i in range(n)
    )


def insert_maximal_mask(masks: list[int], candidate: int) -> bool:
    """Insert into an antichain, retaining only inclusion-maximal masks."""

    if any(candidate | old == old for old in masks):
        return False
    masks[:] = [old for old in masks if old | candidate != candidate]
    masks.append(candidate)
    return True


def simultaneous_fixed_reduction(
    n: int,
    single_arrows: tuple[tuple[int, int, int], ...],
    *,
    validate_all_masks: bool = False,
) -> dict[int, tuple[int, ...]]:
    """Screen every set of doubled nonedges over one Dynkin reduction.

    Igusa--Zhou Theorem 3.13 characterizes survival of a reduced-quiver MGS
    by conditions imposed separately by every multiple edge.  Thus a path has
    a maximal *allowable mask* of nonedges: it is an MGS after doubling any
    subset of that mask.  At each reduced seed and each depth we retain only
    inclusion-maximal masks.

    Let ``F_l`` be the resulting antichain of allowable masks for MGSs of
    length ``l``.  Every doubled-edge quiver has the adjacent no-gap property
    from ``l+1`` to ``l`` exactly when every member of ``F_(l+1)`` is contained
    in a member of ``F_l``.  A failed containment therefore gives an explicit
    multiple-edge mask with an actual missing length, which is rechecked by
    the independent product recursion before being reported.
    """

    reduced = exchange_matrix(n, single_arrows)
    assert representation_type(reduced) == "finite"
    assert all(i < j for i, j, _ in single_arrows)
    single_pairs = {(i, j) for i, j, _ in single_arrows}
    candidates = tuple(
        pair for pair in combinations(range(n), 2) if pair not in single_pairs
    )
    full_mask = (1 << len(candidates)) - 1
    initial = initial_seed(reduced)

    # A layer maps a reduced seed to the antichain of maximal edge masks
    # allowed by paths of this fixed length reaching the seed.
    layer: dict[Seed, list[int]] = {initial: [full_mask]}
    terminal_masks: dict[int, list[int]] = {}
    transition_masks: dict[tuple[Seed, int], int] = {}
    length = 0
    started = time.monotonic()
    while layer:
        next_layer: dict[Seed, list[int]] = {}
        for seed, path_masks in layer.items():
            if all_red(seed):
                antichain = terminal_masks.setdefault(length, [])
                for path_mask in path_masks:
                    insert_maximal_mask(antichain, path_mask)
                continue
            for k in range(n):
                if not is_green(seed[1], k):
                    continue
                child = mutate(seed, k)
                key = (seed, k)
                allowed = transition_masks.get(key)
                if allowed is None:
                    allowed = 0
                    # If the nonedge p--q is replaced by two arrows p->q,
                    # tropical duality changes the current exchange entry by
                    #
                    #   delta b_kj = 2(C_pk C_qj - C_qk C_pj).
                    #
                    # The next C-matrix agrees precisely when the positive
                    # coefficient used to update every non-pivot column is
                    # unchanged.
                    c_matrix = seed[1]
                    exchange = seed[0]
                    for edge_index, (p, q) in enumerate(candidates):
                        if all(
                            max(
                                exchange[k][j]
                                + 2
                                * (
                                    c_matrix[p][k] * c_matrix[q][j]
                                    - c_matrix[q][k] * c_matrix[p][j]
                                ),
                                0,
                            )
                            == max(exchange[k][j], 0)
                            for j in range(n)
                            if j != k
                        ):
                            allowed |= 1 << edge_index
                    transition_masks[key] = allowed
                child_antichain = next_layer.setdefault(child, [])
                for path_mask in path_masks:
                    insert_maximal_mask(child_antichain, path_mask & allowed)
        length += 1
        layer = next_layer
        print(
            f"simultaneous rank {n}: depth={length}, seeds={len(layer)}, "
            f"mask-antichains={sum(len(value) for value in layer.values())}, "
            f"elapsed={time.monotonic()-started:.1f}s",
            flush=True,
        )

    terminal = {
        length: tuple(sorted(masks, reverse=True))
        for length, masks in sorted(terminal_masks.items())
    }
    lengths = sorted(terminal)
    assert lengths and lengths[0] == n
    assert lengths == list(range(lengths[0], lengths[-1] + 1))

    for upper in lengths[1:]:
        lower = upper - 1
        for upper_mask in terminal[upper]:
            if any(upper_mask | lower_mask == lower_mask for lower_mask in terminal[lower]):
                continue
            chosen = tuple(
                candidates[index]
                for index in range(len(candidates))
                if upper_mask & (1 << index)
            )
            assert chosen
            actual_arrows = single_arrows + tuple((i, j, 2) for i, j in chosen)
            actual = exchange_matrix(n, actual_arrows)
            counts = spectrum(reduced, actual)
            if upper in counts and lower not in counts:
                print(
                    "GAP",
                    f"reduction={single_arrows}",
                    f"multiple_pairs={chosen}",
                    f"lengths={sorted(counts)}",
                )
                return terminal
            raise AssertionError(
                "Igusa--Zhou edgewise mask test disagrees with product recursion"
            )

    if validate_all_masks:
        for mask in range(1, full_mask + 1):
            chosen = tuple(
                candidates[index]
                for index in range(len(candidates))
                if mask & (1 << index)
            )
            actual = exchange_matrix(
                n, single_arrows + tuple((i, j, 2) for i, j in chosen)
            )
            direct_lengths = set(spectrum(reduced, actual))
            simultaneous_lengths = {
                depth
                for depth, masks in terminal.items()
                if any(mask | allowed == allowed for allowed in masks)
            }
            assert direct_lengths == simultaneous_lengths, (
                chosen,
                direct_lengths,
                simultaneous_lengths,
            )

    print(
        f"simultaneous rank {n}: candidates={len(candidates)}, "
        f"all {full_mask} nonempty masks have interval length support; "
        f"terminal-antichains={{{', '.join(f'{depth}: {len(masks)}' for depth, masks in terminal.items())}}}"
    )
    return terminal


def dynkin_tree(kind: str, n: int) -> tuple[tuple[int, int, int], ...]:
    if kind == "A" and n >= 1:
        return tuple((i, i + 1, 1) for i in range(n - 1))
    if kind == "D" and n >= 4:
        return ((0, 2, 1), (1, 2, 1)) + tuple(
            (i, i + 1, 1) for i in range(2, n - 1)
        )
    if kind == "E" and n in (6, 7, 8):
        # The central vertex is 2, with arm lengths (1, 2, n-4).
        return ((0, 2, 1), (1, 2, 1), (1, n - 1, 1)) + tuple(
            (i, i + 1, 1) for i in range(2, n - 2)
        )
    raise ValueError(f"unsupported Dynkin type {kind}{n}")


def main() -> None:
    # Sanity checks in ranks one and two.
    a1 = exchange_matrix(1, [])
    assert spectrum(a1, a1) == Counter({1: 1})

    a2 = exchange_matrix(2, [(0, 1, 1)])
    assert spectrum(a2, a2) == Counter({2: 1, 3: 1})

    # BDP Example 3.5: 1 -> 2 -> 3 => 4, with the last arrow doubled.
    # The ME-free version deletes the 3--4 pair entirely.
    actual = exchange_matrix(4, [(0, 1, 1), (1, 2, 1), (2, 3, 2)])
    reduced = exchange_matrix(4, [(0, 1, 1), (1, 2, 1)])
    expected = Counter({4: 1, 5: 7, 6: 6, 7: 7})
    observed = spectrum(reduced, actual)
    print("BDP example:", dict(sorted(observed.items())))
    assert observed == expected

    if len(sys.argv) == 4 and sys.argv[1] == "simple":
        exhaustive_bounded_simple_screen(int(sys.argv[2]), int(sys.argv[3]))
        return
    if len(sys.argv) == 5 and sys.argv[1] == "weighted":
        exhaustive_bounded_weighted_screen(
            int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        )
        return
    if len(sys.argv) == 6 and sys.argv[1] == "random-simple":
        random_late_simple_search(
            int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        )
        return
    if len(sys.argv) == 7 and sys.argv[1] == "basin-k4":
        exchange = exchange_matrix(
            4,
            ((0, 1, 1), (0, 2, 1), (0, 3, 1), (1, 2, 1), (1, 3, 1), (2, 3, 1)),
        )
        random_basin_search(
            exchange,
            int(sys.argv[2]),
            int(sys.argv[3]),
            int(sys.argv[4]),
            int(sys.argv[5]),
            int(sys.argv[6]),
        )
        return
    if len(sys.argv) in (4, 5) and sys.argv[1] == "simultaneous":
        kind = sys.argv[2].upper()
        rank = int(sys.argv[3])
        validate = len(sys.argv) == 5 and sys.argv[4] == "validate"
        simultaneous_fixed_reduction(
            rank, dynkin_tree(kind, rank), validate_all_masks=validate
        )
        return

    ranks = [int(value) for value in sys.argv[1:]] or [3, 4]
    for rank in ranks:
        exhaustive_multiple_edge_screen(rank)


if __name__ == "__main__":
    main()
