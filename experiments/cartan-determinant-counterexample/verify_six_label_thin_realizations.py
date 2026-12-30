"""Verify simultaneous thin matrix coefficients for the survivor orbit list."""

import argparse
import itertools
import json
from pathlib import Path


# Fourteen survivors use a different passing order pair from the first witness
# returned by the integer census. The remaining 79 use the census pair itself.
ORDER_PAIRS = {
    6639: (3104, 142),
    8175: (2050, 1082528),
    44523: (67590, 44320),
    44907: (196614, 1081632),
    44989: (196610, 1090848),
    45039: (68610, 1092896),
    49135: (198662, 1090976),
    61307: (196742, 1082144),
    341487: (68610, 8460),
    345583: (65538, 1049856),
    345979: (65538, 1048832),
    376303: (229510, 67594),
    378863: (67586, 1082656),
    378875: (68610, 1099040),
}

SITES = range(5)
PAIRS = tuple(itertools.product(SITES, repeat=2))
TRIPLES = tuple(itertools.product(SITES, repeat=3))
INVERSE = (
    (-1, 1, 1, 1, 1),
    (1, 0, -1, -1, -1),
    (1, -1, 0, -1, -1),
    (1, -1, -1, 0, -1),
    (1, -1, -1, -1, 0),
)
EMPTY, LEFT, RIGHT, SHARED, PLANE = range(5)
BASIS = ((), ((1, 0),), ((0, 1),), ((1, 1),), ((1, 0), (0, 1)))


def pairs(mask):
    return {(i, j) for i, j in PAIRS if mask & (1 << (5 * i + j))}


def mask(collection):
    return sum(1 << (5 * i + j) for i, j in collection)


def components(vertices, links):
    parts = [{v} for v in vertices]
    for a, b in links:
        first = next(part for part in parts if a in part)
        second = next(part for part in parts if b in part)
        if first is not second:
            first.update(second)
            parts.remove(second)
    return parts


def check_order(order):
    assert all(a != b for a, b in order)
    assert all(
        (a, b) in order for a, m, b in TRIPLES if (a, m) in order and (m, b) in order
    )


def d_dimension(kernel, a, b):
    # The action a->b represents the algebra corner D_ba.
    return (3 if a == b == 0 else int(a == b or a == 0 or b == 0)) + ((b, a) in kernel)


def thin_image(kernel, left, dual_right):
    common = left & dual_right
    shared = {z for z in common if d_dimension(kernel, *z) == 1}
    while True:
        previous = set(shared)
        for a, m, b in TRIPLES:
            if (a, b) not in shared:
                continue
            factors = {(a, m), (m, b)}
            if factors <= left or factors <= dual_right:
                assert factors <= common
                shared.update(factors)
        if shared == previous:
            break
    corners = {}
    for z in PAIRS:
        a, b = z
        if a == b or z in shared:
            corners[z] = SHARED
        elif z in common:
            corners[z] = PLANE
        elif z in left:
            corners[z] = LEFT
        elif z in dual_right:
            corners[z] = RIGHT
        else:
            corners[z] = EMPTY
        assert len(BASIS[corners[z]]) <= d_dimension(kernel, a, b)
    # Multiplication of thin matrix entries in End(U) x End(W*) acts
    # coordinatewise. All the incidence subspaces and all these products
    # are defined over the integers and the inclusions persist over any field.
    for a, m, b in TRIPLES:
        target = corners[a, b]
        for x in BASIS[corners[a, m]]:
            for y in BASIS[corners[m, b]]:
                product = tuple(i * j for i, j in zip(x, y))
                assert product == (0, 0) or target == PLANE or product in BASIS[target]
    return corners, shared


def check_trace(kernel, corners):
    # Each cocenter-dual equation is l*z_b = r*z_a. Basis pairs are
    # (1,0), (0,1), (1,1), so the system consists only of equalities and zeros.
    anchors = {a for a in SITES if (a, a) not in kernel}
    equalities = []
    for a, b in kernel:
        if a == b:
            continue
        for left, right in BASIS[corners[a, b]]:
            if left and right:
                equalities.append((a, b))
            else:
                anchors.add(b if left else a)
    assert all(part & anchors for part in components(SITES, equalities))


def check_tensor_conditions(kernel, left, right):
    actions = []
    for a, b in left:
        actions.extend(((a, j), (b, j)) for j in SITES if (a, j) in kernel)
    for a, b in right:
        actions.extend(((j, a), (j, b)) for j in SITES if (j, a) in kernel)
    assert all(destination in kernel for _, destination in actions)
    top = kernel - {destination for _, destination in actions}
    assert any(
        all(order.index(a) < order.index(b) for a, b in top)
        for order in itertools.permutations(SITES)
    )

    # Compute the image filtration on columns by retaining every distinct
    # nonzero image of a column, without any rational rank calculations.
    parts = components(kernel, actions)
    operators = [
        tuple(
            tuple(sum(INVERSE[j][h] for j in SITES if (i, j) in part) for h in SITES)
            for i in SITES
        )
        for part in parts
    ]
    vectors = {tuple(int(i == j) for i in SITES) for j in SITES}
    for _ in SITES:
        vectors = {
            out
            for operator in operators
            for v in vectors
            if any(out := tuple(sum(x * y for x, y in zip(row, v)) for row in operator))
        }
    assert not vectors
    return top, parts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    records = json.loads(args.census.read_text())["representatives"]
    certificates = []
    for record in records:
        key = record["kernel"]
        kernel = pairs(key)
        u, w = ORDER_PAIRS.get(key, (record["left_order"], record["right_order"]))
        left, right = pairs(u), pairs(w)
        check_order(left)
        check_order(right)
        corners, shared = thin_image(kernel, left, {(b, a) for a, b in right})
        check_trace(kernel, corners)
        top, parts = check_tensor_conditions(kernel, left, right)
        # The center filler has at least two primitive loops in every example.
        assert d_dimension(kernel, 0, 0) - len(BASIS[corners[0, 0]]) >= 2
        certificates.append(
            {
                "kernel": key,
                "left_order": u,
                "right_order": w,
                "shared_off_diagonal": mask(shared),
                "bimodule_top": mask(top),
                "component_masks": sorted(mask(part) for part in parts),
            }
        )
    assert len(certificates) == 93 and set(ORDER_PAIRS) <= {
        r["kernel"] for r in certificates
    }
    output = {
        "field": "arbitrary",
        "realizations": len(certificates),
        "certificates": certificates,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
