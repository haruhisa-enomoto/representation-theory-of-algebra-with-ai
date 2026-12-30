"""All-field simple-summand syzygy returns in the four-axis corners.

Run from the repository with an optional path to four_axis_corner_simple_returns_input.json.
All calculations with algebra and module maps use QPA's right module convention.
"""

import json
import sys
from pathlib import Path
from collections import Counter
from functools import reduce
from itertools import chain
from math import gcd
from importlib.metadata import version
import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_integral_qpa import (
    generator_models,
    realize,
    integral_rank,
    integer_matrix,
    flattened_product,
)
from lib.four_axis_qpa import four_axis


def integer(f):
    a = integer_matrix(f)
    g = reduce(gcd, chain.from_iterable(a), 0)
    if g > 1:
        a = [[x // g for x in row] for row in a]
    return a


def sparse(matrix):
    return [{i: x for i, x in enumerate(row) if x} for row in matrix]


def linear_data():
    _, specs = generator_models()
    alg = four_axis(field=qpa.Field.rational())
    objects = [realize(alg, s) for s in specs[:16]]
    simple = realize(alg, ([0], [{} for _ in range(4)]))
    tops = [m.top().dimension for m in objects]
    maps = [[m.hom_basis_to(n) for n in objects] for m in objects]
    hom = [[len(block) for block in row] for row in maps]
    coords = [
        [
            [[list(r.items()) for r in sparse(integer(f)[: tops[i]])] for f in block]
            for block in row
        ]
        for i, row in enumerate(maps)
    ]
    return simple, objects, tops, hom, coords


def replay(example, data):
    simple, objects, tops, hom, coords = data
    masks = example["masks"]
    terms = example["terms"]
    use = {j for step in terms for j, _ in step}
    keep = [i for i in range(16) if any(mask >> i & 1 for mask in masks)]
    assert all(mask >> j & 1 for mask in masks for j in use)
    target = simple
    last_inc = last_d = last_step = last_ranks = None
    checks = []
    for step in terms:
        sources = [objects[j] for j, pos in step]
        maps = [
            m.hom_basis_to(target)[pos]
            for m, (j, pos) in zip(sources, step, strict=True)
        ]
        dom = qpa.MatrixModule.direct_sum(sources)
        pieces = [
            p.compose(f)
            for p, f in zip(dom.direct_sum_projections(), maps, strict=True)
        ]
        approximation = pieces[0]
        for piece in pieces[1:]:
            approximation = approximation.add(piece)
        d = approximation if last_inc is None else approximation.compose(last_inc)
        if last_d is not None:
            assert d.compose(last_d).is_zero
        matrix = integer(d)
        images = {i: [] for i in keep}
        offset = 0
        for m, (j, _) in zip(sources, step, strict=True):
            block = matrix[offset : offset + m.dimension]
            for i in keep:
                for f in coords[i][j]:
                    images[i].extend(sparse([flattened_product(f, block)]))
            offset += m.dimension
        assert offset == len(matrix)
        ranks = [integral_rank(images[i]) for i in keep]
        if last_ranks is None:
            assert ranks == [tops[i] for i in keep]
        else:
            assert [r + s for r, s in zip(ranks, last_ranks)] == [
                sum(hom[i][j] for j, pos in last_step) for i in keep
            ]
        last_inc = approximation.kernel_inclusion()
        target = last_inc.source
        last_d, last_step, last_ranks = d, step, ranks
        checks.append(dict(ranks=ranks, kernel_dimension=target.dimension))
    # An integral model for the last vector-space kernel. With the preceding
    # rank test, its inclusion identifies it over each field with the full kernel.
    assert all(
        int(x.denominator) == 1 for a in target.arrow_matrices for row in a for x in row
    )
    assert integral_rank(sparse(integer(last_inc))) == target.dimension
    assert integral_rank(sparse(matrix)) == len(matrix) - target.dimension
    to_kernel = [integer(f)[0] for f in simple.hom_basis_to(target)]
    from_kernel = [[row[0] for row in integer(f)] for f in target.hom_basis_to(simple)]
    scalars = [sum(a * b for a, b in zip(u, v)) for u in to_kernel for v in from_kernel]
    assert reduce(gcd, scalars, 0) == 1
    return dict(masks=masks, evaluated_labels=keep, steps=checks, split_composite_gcd=1)


def main():
    table = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("four_axis_corner_simple_returns_input.json")
    )
    profiles = json.loads(table.read_text())
    droot = Path(__file__).resolve().parents[2] / "data/cartan-determinant-counterexample"
    screens = json.loads(
        (droot / "2026-11-20-halfturn-corner-screens.json").read_text()
    )
    ext = json.loads((droot / "2026-11-20-four-axis-corner-ext-words.json").read_text())
    arithmetic = set(screens["arithmetic_masks"])
    previous = set(map(int, ext["witnesses"]))
    data = linear_data()
    # These Hom dimensions have already been certified universally by the
    # eighteen-object integral Hom calculation, including the ungraded T4.
    hom_record = json.loads(
        (droot / "2026-11-20-four-axis-integral-resolutions.json").read_text()
    )["hom_dimensions"]
    assert data[3] == [row[:16] for row in hom_record[:16]]
    results = [replay(profile, data) for profile in profiles]
    counts = Counter()
    decided = set()
    for result in results:
        used = set(result["masks"])
        depth = len(result["steps"])
        assert used <= arithmetic - previous and used.isdisjoint(decided)
        decided |= used
        counts[depth] += len(used)
    assert counts == {2: 95, 3: 12} and len(arithmetic - previous - decided) == 27
    print(
        json.dumps(
            dict(
                qpa_version=version("qpa-rust"),
                depth_counts=dict(counts),
                previous=len(previous),
                verified_masks=sorted(decided),
                remaining=sorted(arithmetic - previous - decided),
                profiles=results,
            ),
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
