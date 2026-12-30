#!/usr/bin/env python3
"""GF(2) falsification search for the all-degree transverse line collapse.

Setting: a quadratic pair ``A <= X (x) Y``, ``C <= Y (x) X`` with
``A intersect tau(C) = 0`` generates universal window chains ``U_d(0)``,
``U_d(1)``.  For subspaces ``E`` of the degree-``n`` source-0 word space and
``F`` of ``U_n(1)``, the coupled children are

    W0 = (E (x) V) intersect (V' (x) F),
    W1 = (F (x) V'') intersect (V''' (x) E),

each appending one alternating letter.  Three claims are searched for
counterexamples over GF(2):

1. line form: F a line inside U_n(1), E <= U_n(0):
   dim W0 + dim W1 <= dim E;
2. general product form (open conjecture): E <= U_n(0), F <= U_n(1):
   dim W0 + dim W1 <= dim(E) dim(F);
3. strong line form: F a line inside U_n(1), E an arbitrary subspace of the
   ambient word space: dim W0 + dim W1 <= dim E.

A control case without transversality confirms that the ``+1`` correction
is realized, so the searches are sensitive to the hypothesis.  All passes
are deterministic with the fixed seed below.
"""

from __future__ import annotations

import itertools
import random

import numpy as np

SEED = 20260801


# ---------- GF(2) linear algebra ----------

def rref(matrix):
    reduced = (np.array(matrix, dtype=np.uint8) % 2).copy()
    if reduced.size == 0:
        return reduced.reshape(0, reduced.shape[1] if reduced.ndim == 2 else 0)
    rows, cols = reduced.shape
    pivot_row = 0
    for col in range(cols):
        pivot = None
        for row in range(pivot_row, rows):
            if reduced[row, col]:
                pivot = row
                break
        if pivot is None:
            continue
        reduced[[pivot_row, pivot]] = reduced[[pivot, pivot_row]]
        for row in range(rows):
            if row != pivot_row and reduced[row, col]:
                reduced[row] ^= reduced[pivot_row]
        pivot_row += 1
        if pivot_row == rows:
            break
    return reduced[:pivot_row]


def kernel(matrix):
    matrix = np.array(matrix, dtype=np.uint8) % 2
    rows, cols = matrix.shape
    reduced = rref(matrix)
    pivots = []
    col = 0
    for row in range(reduced.shape[0]):
        while col < cols and reduced[row, col] == 0:
            col += 1
        pivots.append(col)
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for free_col in free:
        vector = np.zeros(cols, dtype=np.uint8)
        vector[free_col] = 1
        for row, pivot in enumerate(pivots):
            if reduced[row, free_col]:
                vector[pivot] = 1
        basis.append(vector)
    return np.array(basis, dtype=np.uint8).reshape(len(basis), cols)


def intersect(basis1, basis2):
    if basis1.shape[0] == 0 or basis2.shape[0] == 0:
        return np.zeros((0, basis1.shape[1]), dtype=np.uint8)
    stacked = np.vstack([basis1, basis2])
    combos = kernel(stacked.T)
    if combos.shape[0] == 0:
        return np.zeros((0, basis1.shape[1]), dtype=np.uint8)
    vectors = (combos[:, : basis1.shape[0]] @ basis1) % 2
    return rref(vectors)


def all_subspaces(dimension):
    """All subspaces of GF(2)^dimension as rref bases (dimension <= 6)."""
    out = [np.zeros((0, dimension), dtype=np.uint8)]
    for rank_value in range(1, dimension + 1):
        for pivots in itertools.combinations(range(dimension), rank_value):
            free_positions = [
                (row, col)
                for row, pivot in enumerate(pivots)
                for col in range(pivot + 1, dimension)
                if col not in pivots
            ]
            for bits in itertools.product((0, 1), repeat=len(free_positions)):
                matrix = np.zeros((rank_value, dimension), dtype=np.uint8)
                for row, pivot in enumerate(pivots):
                    matrix[row, pivot] = 1
                for (row, col), bit in zip(free_positions, bits):
                    matrix[row, col] = bit
                out.append(matrix)
    return out


# ---------- window-space constructions ----------
# A degree-d window space at source s is a subspace of the tensor product of
# d alternating factors, starting with X for s=0 and Y for s=1.  Coordinates
# are row-major over factor index tuples.


def extend_right(space, dims, new_dim):
    count = space.shape[0]
    ambient = int(np.prod(dims)) if dims else 1
    out = np.zeros((count * new_dim, ambient * new_dim), dtype=np.uint8)
    for row in range(count):
        for unit in range(new_dim):
            out[row * new_dim + unit] = np.kron(
                space[row], np.eye(new_dim, dtype=np.uint8)[unit]
            )
    return out


def extend_left(space, dims, new_dim):
    count = space.shape[0]
    ambient = int(np.prod(dims)) if dims else 1
    out = np.zeros((count * new_dim, new_dim * ambient), dtype=np.uint8)
    for row in range(count):
        for unit in range(new_dim):
            out[row * new_dim + unit] = np.kron(
                np.eye(new_dim, dtype=np.uint8)[unit], space[row]
            )
    return out


def next_window(space0, dims0, space1, dims1):
    """(space0 (x) V) intersect (V' (x) space1) at the source of space0."""
    right_dim = dims0[len(dims0) % 2]
    left_dim = dims0[0]
    return intersect(
        extend_right(space0, dims0, right_dim),
        extend_left(space1, dims1, left_dim),
    )


def tau_matrix(dy, dx):
    """Coordinate map of tau: Y (x) X -> X (x) Y (factor exchange)."""
    swap = np.zeros((dy * dx, dx * dy), dtype=np.uint8)
    for a in range(dy):
        for b in range(dx):
            swap[a * dx + b, b * dy + a] = 1
    return swap


def chains(quad0, quad1, dx, dy, depth):
    """Universal chains U_d(0), U_d(1) for d = 2..depth."""
    windows0 = {2: rref(quad0)}
    windows1 = {2: rref(quad1)}
    dims0 = [dx, dy]
    dims1 = [dy, dx]
    for degree in range(3, depth + 1):
        windows0[degree] = next_window(
            windows0[degree - 1], dims0, windows1[degree - 1], dims1
        )
        windows1[degree] = next_window(
            windows1[degree - 1], dims1, windows0[degree - 1], dims0
        )
        dims0 = dims0 + [dims0[(degree - 1) % 2]]
        dims1 = dims1 + [dims1[(degree - 1) % 2]]
    return windows0, windows1


def dims_at(dx, dy, degree):
    dims0 = [(dx if i % 2 == 0 else dy) for i in range(degree)]
    dims1 = [(dy if i % 2 == 0 else dx) for i in range(degree)]
    return dims0, dims1


def spans_of(space, sample=None):
    """Subspaces of a row space via subspaces of its coordinate space."""
    rank_value = space.shape[0]
    if rank_value == 0:
        return []
    if sample is None and rank_value <= 5:
        subs = all_subspaces(rank_value)
    else:
        subs = [np.zeros((0, rank_value), dtype=np.uint8)]
        seen = set()
        for _ in range(sample or 200):
            rows = random.randint(1, rank_value)
            candidate = rref(
                np.array(
                    [
                        [random.randint(0, 1) for _ in range(rank_value)]
                        for _ in range(rows)
                    ],
                    dtype=np.uint8,
                )
            )
            key = (candidate.shape[0], candidate.tobytes())
            if key not in seen:
                seen.add(key)
                subs.append(candidate)
        subs.append(np.eye(rank_value, dtype=np.uint8))
    out = []
    for sub in subs:
        if sub.shape[0]:
            out.append(rref((sub @ space) % 2))
        else:
            out.append(sub @ space)
    return out


def lines_of(space):
    rank_value = space.shape[0]
    out = []
    for bits in itertools.product((0, 1), repeat=rank_value):
        if not any(bits):
            continue
        vector = np.zeros(space.shape[1], dtype=np.uint8)
        for index, bit in enumerate(bits):
            if bit:
                vector ^= space[index]
        out.append(vector.reshape(1, -1))
    return out


def random_subspace(ambient, max_dim):
    rows = random.randint(1, max_dim)
    return rref(
        np.array(
            [
                [random.randint(0, 1) for _ in range(ambient)]
                for _ in range(rows)
            ],
            dtype=np.uint8,
        )
    )


def transverse_pairs(dx, dy, exhaustive, n_random):
    tau = tau_matrix(dy, dx)
    subs_a = all_subspaces(dx * dy)
    subs_c = all_subspaces(dy * dx)
    if exhaustive:
        raw = [(a, c) for a in subs_a for c in subs_c]
    else:
        raw = [
            (random.choice(subs_a), random.choice(subs_c))
            for _ in range(n_random)
        ]
    for quad0, quad1 in raw:
        if quad0.shape[0] == 0 or quad1.shape[0] == 0:
            continue
        if intersect(quad0, rref((quad1 @ tau) % 2)).shape[0] != 0:
            continue
        yield quad0, quad1


# ---------- the three searched claims ----------

def run_line_case(dx, dy, exhaustive, n_random, tag):
    """Line form with E inside the universal window, parent degrees 4, 5."""
    n_transverse = 0
    n_even = 0
    n_odd = 0
    violations = []
    for quad0, quad1 in transverse_pairs(dx, dy, exhaustive, n_random):
        n_transverse += 1
        windows0, windows1 = chains(quad0, quad1, dx, dy, 5)
        dims0_4, dims1_4 = dims_at(dx, dy, 4)
        for parent0, parent1, d0, d1 in (
            (windows0[4], windows1[4], dims0_4, dims1_4),
            (windows1[4], windows0[4], dims1_4, dims0_4),
        ):
            if parent0.shape[0] == 0 or parent1.shape[0] == 0:
                continue
            for line in lines_of(parent1):
                full0 = next_window(parent0, d0, line, d1)
                full1 = next_window(line, d1, parent0, d0)
                cap = full0.shape[0] + full1.shape[0]
                if cap <= 1:
                    continue
                for child in spans_of(parent0):
                    rank_value = child.shape[0]
                    if rank_value == 0 or cap <= rank_value:
                        continue
                    child0 = next_window(child, d0, line, d1)
                    child1 = next_window(line, d1, child, d0)
                    n_even += 1
                    if child0.shape[0] + child1.shape[0] > rank_value:
                        violations.append(
                            ("even-line d4", dx, dy, rank_value,
                             child0.shape[0], child1.shape[0])
                        )
        parents0 = [windows0[4]] + spans_of(windows0[4], sample=6)
        parents1 = [windows1[4]] + spans_of(windows1[4], sample=6)
        for upper0 in parents0[:4]:
            for upper1 in parents1[:4]:
                if upper0.shape[0] == 0 or upper1.shape[0] == 0:
                    continue
                child_full0 = next_window(upper0, dims0_4, upper1, dims1_4)
                child_full1 = next_window(upper1, dims1_4, upper0, dims0_4)
                if child_full0.shape[0] == 0 or child_full1.shape[0] == 0:
                    continue
                d0_5 = dims0_4 + [dx]
                d1_5 = dims1_4 + [dy]
                for line in lines_of(child_full1):
                    full0 = next_window(child_full0, d0_5, line, d1_5)
                    full1 = next_window(line, d1_5, child_full0, d0_5)
                    cap = full0.shape[0] + full1.shape[0]
                    if cap <= 1:
                        continue
                    for child in spans_of(child_full0):
                        rank_value = child.shape[0]
                        if rank_value == 0 or cap <= rank_value:
                            continue
                        child0 = next_window(child, d0_5, line, d1_5)
                        child1 = next_window(line, d1_5, child, d0_5)
                        n_odd += 1
                        if child0.shape[0] + child1.shape[0] > rank_value:
                            violations.append(
                                ("odd-line d5", dx, dy, rank_value,
                                 child0.shape[0], child1.shape[0])
                            )
    print(
        f"[{tag}] transverse pairs: {n_transverse}, "
        f"even-line tests: {n_even}, odd-line tests: {n_odd}, "
        f"violations: {len(violations)}"
    )
    for row in violations[:20]:
        print("  VIOLATION:", row)
    return violations


def run_general_case(dx, dy, exhaustive, n_random, depths, tag):
    """General product form on subspace pairs of U_n(0) x U_n(1)."""
    n_transverse = 0
    n_tests = {degree: 0 for degree in depths}
    violations = []
    for quad0, quad1 in transverse_pairs(dx, dy, exhaustive, n_random):
        n_transverse += 1
        windows0, windows1 = chains(quad0, quad1, dx, dy, max(depths))
        for degree in depths:
            parent0, parent1 = windows0[degree], windows1[degree]
            if parent0.shape[0] == 0 or parent1.shape[0] == 0:
                continue
            d0, d1 = dims_at(dx, dy, degree)
            full0 = next_window(parent0, d0, parent1, d1)
            full1 = next_window(parent1, d1, parent0, d0)
            cap = full0.shape[0] + full1.shape[0]
            if cap == 0:
                continue
            children0 = (
                spans_of(parent0)
                if parent0.shape[0] <= 4
                else spans_of(parent0, sample=40)
            )
            children1 = (
                spans_of(parent1)
                if parent1.shape[0] <= 4
                else spans_of(parent1, sample=40)
            )
            for left in children0:
                left_dim = left.shape[0]
                if left_dim == 0:
                    continue
                for right in children1:
                    right_dim = right.shape[0]
                    if right_dim == 0 or cap <= left_dim * right_dim:
                        continue
                    child0 = next_window(left, d0, right, d1)
                    child1 = next_window(right, d1, left, d0)
                    n_tests[degree] += 1
                    if child0.shape[0] + child1.shape[0] > left_dim * right_dim:
                        violations.append(
                            (f"general d{degree}", dx, dy,
                             left_dim, right_dim,
                             child0.shape[0], child1.shape[0])
                        )
    print(
        f"[{tag}] transverse pairs: {n_transverse}, "
        f"tests: {dict(n_tests)}, violations: {len(violations)}"
    )
    for row in violations[:20]:
        print("  VIOLATION:", row)
    return violations


def run_arbitrary_e_case(dx, dy, n_random, depths, tag):
    """Strong line form: E arbitrary in the ambient word space."""
    n_transverse = 0
    n_tests = {degree: 0 for degree in depths}
    violations = []
    for quad0, quad1 in transverse_pairs(dx, dy, False, n_random):
        n_transverse += 1
        windows0, windows1 = chains(quad0, quad1, dx, dy, max(depths))
        for degree in depths:
            if windows1[degree].shape[0] == 0:
                continue
            d0, d1 = dims_at(dx, dy, degree)
            ambient0 = int(np.prod(d0))
            for line in lines_of(windows1[degree])[:7]:
                for _ in range(6):
                    child = random_subspace(ambient0, min(ambient0, 6))
                    rank_value = child.shape[0]
                    child0 = next_window(child, d0, line, d1)
                    child1 = next_window(line, d1, child, d0)
                    n_tests[degree] += 1
                    if child0.shape[0] + child1.shape[0] > rank_value:
                        violations.append(
                            (f"arbE d{degree}", dx, dy, rank_value,
                             child0.shape[0], child1.shape[0])
                        )
    print(
        f"[{tag}] transverse pairs: {n_transverse}, tests: {dict(n_tests)}, "
        f"violations: {len(violations)}"
    )
    for row in violations[:20]:
        print("  VIOLATION:", row)
    return violations


def control_nontransverse(dx, dy):
    """Control: without transversality the +1 correction is realized."""
    x = np.zeros(dx, dtype=np.uint8)
    x[0] = 1
    y = np.zeros(dy, dtype=np.uint8)
    y[0] = 1
    quad0 = np.kron(x, y).reshape(1, -1)
    quad1 = np.kron(y, x).reshape(1, -1)
    windows0, windows1 = chains(quad0, quad1, dx, dy, 4)
    dims0_4, dims1_4 = dims_at(dx, dy, 4)
    child0 = next_window(windows0[4], dims0_4, windows1[4], dims1_4)
    child1 = next_window(windows1[4], dims1_4, windows0[4], dims0_4)
    r = windows0[4].shape[0]
    u, v = child0.shape[0], child1.shape[0]
    status = "OK" if u + v == r + 1 else "UNEXPECTED"
    print(
        f"[control nontransverse] r={r} u={u} v={v} "
        f"(expect u+v = r+1 = 2): {status}"
    )
    if status != "OK":
        raise AssertionError("nontransverse control failed")


def main() -> None:
    random.seed(SEED)
    control_nontransverse(2, 2)
    violations = []
    violations += run_line_case(2, 2, True, 0, tag="line dx=dy=2 exhaustive")
    violations += run_line_case(2, 3, False, 4000, tag="line dx=2 dy=3 random")
    violations += run_line_case(3, 2, False, 4000, tag="line dx=3 dy=2 random")
    violations += run_general_case(
        2, 2, True, 0, [3, 4, 5], tag="product dx=dy=2 exhaustive"
    )
    violations += run_general_case(
        2, 3, False, 2000, [3, 4, 5], tag="product dx=2 dy=3 random"
    )
    violations += run_general_case(
        3, 2, False, 2000, [3, 4, 5], tag="product dx=3 dy=2 random"
    )
    violations += run_arbitrary_e_case(
        2, 2, 1500, [3, 4, 5], tag="arbE dx=dy=2 random"
    )
    violations += run_arbitrary_e_case(
        2, 3, 800, [3, 4, 5], tag="arbE dx=2 dy=3 random"
    )
    violations += run_arbitrary_e_case(
        3, 2, 800, [3, 4, 5], tag="arbE dx=3 dy=2 random"
    )
    print("TOTAL VIOLATIONS:", len(violations))
    if violations:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
