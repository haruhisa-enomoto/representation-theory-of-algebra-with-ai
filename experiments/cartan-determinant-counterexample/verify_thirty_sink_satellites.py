"""Weight-nine delta from the canonical 165-site crossing data and orientation."""

from collections import Counter
import json
from pathlib import Path
from itertools import permutations


def run():
    data = json.loads(Path(__file__).with_name("balanced_165_profile.json").read_text())
    old_sites = range(5)
    on_arc = {}
    private_sites = set()
    changed = []
    next_site = 5
    for i, j in permutations(old_sites, 2):
        counts = data[
            "satellites_per_increasing_arc"
            if i < j
            else "satellites_per_decreasing_arc"
        ]
        sites = []
        for kind in ("original", "private", "extra"):
            for index in range(counts[kind]):
                sites.append(next_site)
                if kind == "private":
                    private_sites.add(next_site)
                if kind == "original" and i > j and index in (1, 2, 3):
                    changed.append((next_site, i, j))
                next_site += 1
        on_arc[i, j] = sites
    assert next_site == 165
    removed = {frozenset(pair) for pair in data["removed_upper_pairs"]}
    order = {v: i for i, v in enumerate(data["ordinary_peeling_order"])}
    # The new ordinary cut is x in place of 1+x.
    delta = [0, 0, 0]
    cells = Counter()
    for v, tail, head in changed:
        opposite = on_arc[head, tail]
        third_old = [k for k in old_sites if k not in (tail, head)]
        delta[0] -= 30 + 6 * len(third_old)
        delta[0] -= sum(4 + (2 if w in private_sites else 1) for w in opposite)

        # Reciprocal reverse brick, old return triangle, initial and terminal triangles,
        # two new terminal triangles. The reverse leaf reciprocal delta vanishes.
        delta[1] += -3 - 31 - 9 - 11 + 6
        delta[2] -= 3  # the three initial/reverse pairs each lose their old mark
        for w in third_old + opposite:
            destination_first = 2 if w in old_sites or w in private_sites else 1
            if frozenset((v, w)) not in removed:
                cells["unchanged", destination_first] += 1
                delta[1] -= 2 * (2 + destination_first)
                delta[2] -= destination_first
            elif w not in order or order[v] < order[w]:
                cells["outgoing", destination_first] += 1
                delta[1] -= destination_first
            else:
                cells["incoming", destination_first] += 1

    assert len(changed) == 30 and sum(cells.values()) == 390
    assert cells == {
        ("unchanged", 1): 186,
        ("unchanged", 2): 150,
        ("outgoing", 1): 9,
        ("outgoing", 2): 30,
        ("incoming", 1): 15,
    }
    # Check the four-site null vector of the satellite block modulo two.
    support = {61, 70, 121, 122}
    changed_ids = {v for v, _, _ in changed}
    assert support & changed_ids == {121, 122}
    old_arrivals = {}
    odd_rows = set()
    for (tail, head), sites in on_arc.items():
        for v in sites:
            active_on_support = 0
            for (next_tail, next_head), next_sites in on_arc.items():
                if head != next_tail:
                    continue
                for w in support.intersection(next_sites):
                    if frozenset((v, w)) in removed:
                        active = v not in private_sites and order[v] < order[w]
                    else:
                        active = w in changed_ids
                    active_on_support += active
            if active_on_support % 2:
                odd_rows.add(v)
            if v in support and v in changed_ids:
                old_arrivals[v] = (
                    tail,
                    head,
                    tuple(
                        k
                        for k in old_sites
                        if k not in (tail, head) and frozenset((v, k)) not in removed
                    ),
                )
    assert odd_rows == support and old_arrivals[121] == old_arrivals[122]
    original = (18510, 26462, 5510)
    result = {}
    for name, left_second in [("indecomposable", 3), ("full_quotient", 7)]:
        baseline = [x + y for x, y in zip(original, delta, strict=True)]
        # The ten new old products contribute one reciprocal one-upper sector
        # and nine marked two-upper components each.
        baseline[1] += 10 * (2 * 6 + left_second * 2)
        baseline[2] += 10 * 9
        final_at_zero = [baseline[0], baseline[1] - 64 * 8, baseline[2] - 64 * 3]
        result[name] = {
            "before_final_64": baseline,
            "final_at_r_zero": final_at_zero,
            "slope_in_r": [0, 1, 1],
            "middle_excess": final_at_zero[1] - final_at_zero[0] - final_at_zero[2],
        }
    print(
        json.dumps(
            {
                "changed": len(changed),
                "satellite_parity_support": sorted(support),
                "rewiring_delta_without_old_products": delta,
                "incident_counts": {
                    f"{s}_{d}": n for (s, d), n in sorted(cells.items())
                },
                "profile": result,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    run()
