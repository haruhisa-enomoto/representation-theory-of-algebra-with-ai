"""Certify the level-two upper bound on nine-point posets containing a bounded crown."""

import json
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from typing import Iterator

Order = tuple[int, ...]  # Row i is the bit set of strict predecessors of i.
OUTPUT = Path("data/corner-global-dimension/nine-point-posets.json")
CRITICAL_CHAINS = ((1, 1, 1, 1), (2, 2, 2), (1, 3, 3))


def points(mask: int) -> Iterator[int]:
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def opposite(order: Order) -> Order:
    return tuple(
        sum(1 << i for i, row in enumerate(order) if row & (1 << j))
        for j in range(len(order))
    )


def induced(order: Order, vertices: tuple[int, ...]) -> Order:
    return tuple(
        sum(1 << j for j, other in enumerate(vertices) if order[i] & (1 << other))
        for i in vertices
    )


def bounded_crown(half_size: int) -> Order:
    lower = [0] + [1] * half_size
    for i in range(half_size):
        adjacent = (i, (i + 1) % half_size)
        lower.append(1 + sum(1 << (1 + j) for j in adjacent))
    lower.append((1 << len(lower)) - 1)
    return tuple(lower)


def extensions(order: Order, crown_size: int) -> Iterator[Order]:
    """Insert the next outside point, respecting the fixed order of outside labels."""
    upper = opposite(order)
    lower_ideals = [
        s for s in range(1 << len(order)) if all(order[i] & ~s == 0 for i in points(s))
    ]
    # A previously inserted outside point cannot lie above the new one.
    upper_filters = [
        s for s in range(1 << crown_size) if all(upper[i] & ~s == 0 for i in points(s))
    ]
    new_bit = 1 << len(order)
    for above in upper_filters:
        upper_points = tuple(points(above))
        for below in lower_ideals:
            if all(below & ~order[i] == 0 for i in upper_points):
                yield tuple(
                    row | new_bit if above & (1 << i) else row
                    for i, row in enumerate(order)
                ) + (below,)


def remove_two_minimal_layers(order: Order) -> Order:
    remaining = (1 << len(order)) - 1
    for _ in range(2):
        minima = sum(1 << i for i in points(remaining) if order[i] & remaining == 0)
        remaining &= ~minima
    return induced(order, tuple(points(remaining)))


def disjoint_chain_sizes(order: Order) -> tuple[int, ...]:
    """Return the chain-component sizes, or () if some component is not a chain."""
    upper = opposite(order)
    remaining = (1 << len(order)) - 1
    sizes = []
    while remaining:
        i = next(points(remaining))
        component = order[i] | upper[i] | (1 << i)
        if any((order[j] | upper[j] | (1 << j)) != component for j in points(component)):
            return ()
        remaining &= ~component
        sizes.append(component.bit_count())
    return tuple(sorted(sizes))


@cache
def finite_subspace_type(order: Order) -> bool:
    if len(order) > 7:
        raise ValueError("Kleiner test here is restricted to at most seven points")
    for shape in CRITICAL_CHAINS:
        for vertices in combinations(range(len(order)), sum(shape)):
            if disjoint_chain_sizes(induced(order, vertices)) == shape:
                return False
    return True


def certificate(order: Order) -> str:
    upper = opposite(order)
    if order.count(0) == upper.count(0) == 1:
        return "bounded"
    if finite_subspace_type(remove_two_minimal_layers(order)):
        return "remove_minima"
    if finite_subspace_type(remove_two_minimal_layers(upper)):
        return "remove_maxima"
    raise AssertionError(f"Uncertified order {order}")


def enumerate_crown(half_size: int) -> dict:
    crown = bounded_crown(half_size)
    counts = Counter()
    levels = Counter()

    def visit(order: Order) -> None:
        levels[len(order)] += 1
        if len(order) == 9:
            counts[certificate(order)] += 1
            return
        for extension in extensions(order, len(crown)):
            visit(extension)

    visit(crown)
    return {"labelled_orders_by_size": dict(levels), "certificates_at_nine": dict(counts)}


def main() -> None:
    for shape in CRITICAL_CHAINS:
        order = []
        for size in shape:
            start = len(order)
            order.extend(((1 << i) - 1) << start for i in range(size))
        assert not finite_subspace_type(tuple(order))
        assert all(
            finite_subspace_type(induced(tuple(order), vertices))
            for vertices in combinations(range(len(order)), len(order) - 1)
        )
    assert finite_subspace_type(tuple((1 << i) - 1 for i in range(7)))
    output = {str(2 * h + 2): enumerate_crown(h) for h in (2, 3)}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    report = json.dumps(output, indent=2, sort_keys=True) + "\n"
    OUTPUT.write_text(report)
    print(report, end="")


if __name__ == "__main__":
    main()
