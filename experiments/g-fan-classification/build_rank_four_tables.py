"""Emit the appendix tables of the canonical rank-four manuscript.

The program reads the verified rank-four catalog and produces two LaTeX
fragments: one row per connected class, giving a bound quiver whose g-fan is
the stored representative in the stored coordinates, and one row per
decomposable class, naming its indecomposable factors.

Run from the repository root:

    uv run python experiments/g-fan-classification/build_rank_four_tables.py \
        --out paper/convex-g-fans-rank-four

The catalog stores, for each class, an algebra expression together with a
permutation ``p`` and a sign ``s`` such that the representative ray ``w``
attached to an algebra-coordinate ray ``v`` is ``w_i = s v_{p_i}``.  Renaming
the idempotent at algebra vertex ``p_i`` to ``i`` realises the permutation,
and passing to the opposite algebra realises the sign, because the duality
``Hom_A(-,A)[1]`` negates g-vectors.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.g_fan_geometry import (  # noqa: E402
    canonical,
    coordinate_subfan,
    normalize,
    transform,
)
from lib.g_fan_source import read_numerical_table  # noqa: E402

CATALOG = "data/g-fan-classification/rank-four-classification.json"
PRODUCTS = "data/g-fan-classification/rank-four-products.json"
AHIKM3 = "references/items/arxiv/2508.18678v1/source"

# The extra rays of a convex rank-two g-fan in the closed quadrant spanned by
# the first positive and the second negative coordinate vector, indexed by the
# minimal left and right generator numbers of the corresponding Peirce
# bimodule.
QUADRANT = {
    (0, 0): (),
    (1, 1): ((1, -1),),
    (1, 2): ((1, -1), (1, -2)),
    (2, 1): ((1, -1), (2, -1)),
}
SYMBOL = {(0, 0): "00", (1, 1): "11", (1, 2): "12", (2, 1): "21"}
OPPOSITE_SYMBOL = {(0, 0): (0, 0), (1, 1): (1, 1), (1, 2): (2, 1), (2, 1): (1, 2)}


def fan_from_entry(entry):
    rays = [tuple(v) for v in entry["rays"]]
    return normalize(rays, [[rays[i] for i in c] for c in entry["maximal_cones"]])


def relabelled_algebra(example, permutation, sign):
    """Rename vertices by ``permutation`` and take the opposite when sign is -1."""
    rank = example["rank"]
    position = {permutation[i]: i for i in range(rank)}
    arrows = [(position[a], position[b]) for a, b in example["arrows"]]
    paths = [tuple(position[v] for v in path) for path in example["zero_paths"]]
    if sign == -1:
        arrows = [(b, a) for a, b in arrows]
        paths = [tuple(reversed(path)) for path in paths]
    return sorted(arrows), sorted(paths)


def rank_two_fan(left, right):
    """The labelled convex rank-two g-fan with the given Peirce data."""
    rays = {(1, 0), (-1, 0), (0, 1), (0, -1)}
    rays.update(QUADRANT[left])
    rays.update((y, x) for x, y in QUADRANT[right])
    cyclic = sorted(rays, key=_angle)
    cones = [[cyclic[i], cyclic[(i + 1) % len(cyclic)]] for i in range(len(cyclic))]
    return normalize(sorted(rays), cones)


def _angle(v):
    from math import atan2

    return atan2(v[1], v[0])


def rank_two_labels():
    """Map each labelled convex rank-two g-fan to its ordered pair of symbols."""
    labels = {}
    for left in QUADRANT:
        for right in QUADRANT:
            labels[rank_two_fan(left, right)] = (left, right)
    if len(labels) != 16:
        raise ValueError("Expected 16 labelled convex rank-two g-fans")
    return labels


def rank_three_representatives():
    """Map the canonical form of each published rank-three fan to its number."""
    rows = json.load(open(PRODUCTS))["rank_three_fans"]
    table = read_numerical_table(AHIKM3)
    if set(table) != set(range(1, 62)):
        raise ValueError("Unexpected rank-three source table")
    result = {}
    for row in rows:
        fan = fan_from_entry(row)
        key = canonical(fan)
        number = row["source_table_number"]
        if result.setdefault(key, number) != number:
            raise ValueError("Two source numbers for one rank-three class")
    if len(result) != 61:
        raise ValueError("Expected 61 rank-three classes")
    return result


def blocks_of(fan):
    """Return the connected coordinate blocks of a fan, as sorted tuples."""
    rays, _ = fan
    n = len(rays[0])
    label = list(range(n))
    for ray in rays:
        support = [i for i, x in enumerate(ray) if x]
        for i in support[1:]:
            a, b = label[support[0]], label[i]
            label = [a if x == b else x for x in label]
    groups = {}
    for i, x in enumerate(label):
        groups.setdefault(x, []).append(i)
    return sorted((tuple(g) for g in groups.values()), key=lambda g: (-len(g), g))


def oriented_rank_two_name(pair):
    """Name a rank-two block up to coordinate permutation only."""
    left, right = pair
    both = sorted((SYMBOL[left], SYMBOL[right]))
    return "\\Pi\\{" + ",".join(f"\\mathsf{{{x}}}" for x in both) + "\\}"


def describe_decomposable(fan, three, two):
    parts = []
    for block in blocks_of(fan):
        if len(block) == 1:
            parts.append(("1", "\\Pi_{1}"))
        elif len(block) == 2:
            pair = two[coordinate_subfan(fan, block)]
            parts.append(("2", oriented_rank_two_name(pair)))
        elif len(block) == 3:
            number = three[canonical(coordinate_subfan(fan, block))]
            parts.append(("3", f"\\Theta_{{{number}}}"))
        else:
            raise ValueError("Unexpected block size")
    return parts


def quiver_text(arrows, paths):
    """Emit each item as its own math group so the table column can break."""
    arrow_text = ", ".join(f"${a + 1}{b + 1}$" for a, b in arrows)
    if paths:
        path_text = ", ".join(
            "$" + "".join(str(v + 1) for v in path) + "$" for path in paths
        )
    else:
        path_text = "---"
    return arrow_text, path_text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--catalog", default=CATALOG)
    args = parser.parse_args()

    catalog = json.load(open(args.catalog))
    examples = catalog["examples"]
    three = rank_three_representatives()
    two = rank_two_labels()

    connected, decomposable = {}, {}
    kinds = Counter()
    for entry in catalog["classes"]:
        fan = fan_from_entry(entry)
        rays, cones = fan
        number = entry["number"]
        kinds[entry["kind"]] += 1
        if entry["kind"] == "connected":
            example = examples[entry["algebra"]["example"]]
            move = entry["algebra_to_representative"]
            if transform(fan_from_entry(example), move["permutation"], move["sign"]) != fan:
                raise ValueError(f"Class {number}: stored coordinate map is wrong")
            arrows, paths = relabelled_algebra(example, move["permutation"], move["sign"])
            arrow_text, path_text = quiver_text(arrows, paths)
            connected[number] = (
                f"{number} & {len(rays)} & {len(cones)} & {arrow_text} & {path_text}"
                " \\\\"
            )
        else:
            parts = describe_decomposable(fan, three, two)
            shape = "+".join(rank for rank, _ in parts)
            factors = " \\times ".join(name for _, name in parts)
            decomposable[number] = (
                f"{number} & {shape} & {len(rays)} & {len(cones)} & ${factors}$ \\\\"
            )

    out = Path(args.out)
    rows = lambda d: "\n".join(d[k] for k in sorted(d)) + "\n"
    (out / "table-connected.tex").write_text(rows(connected))
    (out / "table-decomposable.tex").write_text(rows(decomposable))

    summary = {
        "classes": len(catalog["classes"]),
        "connected": kinds["connected"],
        "decomposable": sum(v for k, v in kinds.items() if k != "connected"),
        "max_rays": max(len(fan_from_entry(e)[0]) for e in catalog["classes"]),
        "max_cones": max(len(e["maximal_cones"]) for e in catalog["classes"]),
        "max_arrows": max(len(examples[e["algebra"]["example"]]["arrows"])
                          for e in catalog["classes"] if e["kind"] == "connected"),
        "max_relation_length": max(
            len(p) - 1
            for e in catalog["classes"] if e["kind"] == "connected"
            for p in examples[e["algebra"]["example"]]["zero_paths"]
        ),
        "distinct_examples": len({e["algebra"]["example"]
                                  for e in catalog["classes"] if e["kind"] == "connected"}),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
