"""Verify the finite modules of the twisted genus-two polygon over Q."""

import json
from importlib.metadata import version

import qpa


VERTICES = ["o", "a", "b", "c", "d", "z"]
SIDES = ["a", "b", "a", "b", "c", "d", "c", "d"]
START = [0, 0, 1, 1, 0, 0, 1, 1]


def polygon_algebra(separate_handles=False):
    arrows = []
    for middle in VERTICES[1:-1]:
        for position in range(2):
            arrows.append(("o", middle, f"{middle}p{position}"))
            arrows.append((middle, "z", f"{middle}s{position}"))
    parent = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(VERTICES, arrows))
    starts, ends = [], []
    for middle, side in zip(SIDES, START, strict=True):
        last = parent.generator(f"{middle}s{side}")
        starts.append(parent.generator(f"{middle}p{side}") * last)
        ends.append(parent.generator(f"{middle}p{1 - side}") * last)
    relations = [ends[j] - starts[(j + 1) % 8] for j in range(8)]
    relations[7] = relations[7] - starts[0]
    if separate_handles:
        relations.append(starts[4] - starts[0] - starts[0] - starts[0])
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == (29 if separate_handles else 30)
    return algebra.as_quiver_algebra()


def module(algebra, dimensions, blocks):
    # Written matrices act on columns. QPA uses right row actions on the
    # same quiver and reads products in traversal order.
    actions = [(name, list(map(list, zip(*matrix)))) for name, matrix in blocks.items()]
    return algebra.module_from_integer_matrices(dimensions, actions)


def lower(algebra, keep_sink):
    blocks = {}
    for middle in VERTICES[1:-1]:
        blocks[f"{middle}p0"] = [[1], [0]]
        blocks[f"{middle}p1"] = [[0], [1]]
        if keep_sink:
            blocks[f"{middle}s0"] = [[1, 1]]
            blocks[f"{middle}s1"] = [[2, 1]] if middle == "d" else [[1, 1]]
    return module(algebra, [1, 2, 2, 2, 2, int(keep_sink)], blocks)


def at_vertex(algebra, index, size=1):
    dims = [0] * len(VERTICES)
    dims[index] = size
    return module(algebra, dims, {})


def sink_injective(algebra, copies, corners):
    basis_size = 1 + max(index for index, _ in corners)
    blocks = {}
    for middle in VERTICES[1:-1]:
        for side in range(2):
            first = [[0] * (basis_size * copies) for _ in range(2 * copies)]
            last = [[0] * (2 * copies) for _ in range(copies)]
            for r in range(copies):
                last[r][2 * r + side] = 1
                for j, (edge, occurrence) in enumerate(zip(SIDES, START, strict=True)):
                    if middle != edge:
                        continue
                    entry = j if side == occurrence else (j + 1) % 8
                    weight = 2 if j == 7 and side != occurrence else 1
                    index, factor = corners[entry]
                    first[2 * r + occurrence][basis_size * r + index] = weight * factor
            blocks[f"{middle}p{side}"] = first
            blocks[f"{middle}s{side}"] = last
    return module(algebra, [basis_size * copies] + [2 * copies] * 4 + [copies], blocks)


def upper_kernel(injective, target, matrix):
    maps = [matrix] + [[[0] for _ in range(n)] for n in injective.dimension_vector[1:]]
    return injective.homomorphism_to(target, maps).kernel()


def upper_tests(algebra, separate_handles=False):
    corners = [(j, 1) for j in range(8)]
    if separate_handles:
        corners[4:] = [(0, 3), (4, 1), (5, 1), (6, 1)]
    basis_size = 1 + max(index for index, _ in corners)
    ordinary = [at_vertex(algebra, i) for i in range(1, 5)]
    injective = sink_injective(algebra, 1, corners)
    source = at_vertex(algebra, 0)
    for index, factor in corners:
        matrix = [[factor * int(r == index)] for r in range(basis_size)]
        ordinary.append(upper_kernel(injective, source, matrix))
    triple_injective = sink_injective(algebra, 3, corners)
    triple_source = at_vertex(algebra, 0, 3)
    skew = []
    for c, p, r in ([(0, 1, 3), (4, 5, 7)] if separate_handles else [(0, 1, 3)]):
        entries = [(0, 1, c), (0, 2, p), (1, 2, r)]
        matrix = [[0] * 3 for _ in range(3 * basis_size)]
        for row, column, path in entries:
            index, factor = corners[path]
            matrix[basis_size * row + index][column] = factor
            matrix[basis_size * column + index][row] = -factor
        skew.append(upper_kernel(triple_injective, triple_source, matrix))
    return ordinary, skew


def witnesses(algebra):
    seven = {
        "ap0": [[1]], "ap1": [[2]], "as0": [[1]], "as1": [[1]],
        "bp0": [[1]], "bp1": [[1]], "bs0": [[2]], "bs1": [[1]],
        "cp0": [[1]], "cp1": [[1]], "cs0": [[1]], "cs1": [[1]],
        "dp0": [[1], [2]], "dp1": [[1], [1]], "ds0": [[1, 0]], "ds1": [[0, 1]],
    }
    eight = {
        "ap0": [[1, 0], [0, 2]], "ap1": [[1, 0], [0, 1]],
        "as0": [[1, 0]], "as1": [[0, 1]],
        "bp0": [[1, 0]], "bp1": [[0, 1]], "bs0": [[1]], "bs1": [[2]],
        "cp0": [[2, 0]], "cp1": [[2, 0]], "cs0": [[1]], "cs1": [[1]],
        "dp0": [[2, 0]], "dp1": [[2, 0]], "ds0": [[1]], "ds1": [[1]],
    }
    return (module(algebra, [1, 1, 1, 1, 2, 1], seven),
            module(algebra, [2, 2, 1, 1, 1, 1], eight))


def marked_arrow_tests(algebra):
    lowers, uppers = [], []
    source_blocks, sink_blocks = {}, {}
    for i, middle in enumerate(VERTICES[1:-1], start=1):
        dims = [0] * len(VERTICES)
        dims[i] = 1
        if middle in ("a", "c"):
            dims[-1] = 1
            lowers.append(module(algebra, dims, {f"{middle}s1": [[1]]}))
            source_blocks[f"{middle}p0"] = [[1], [0]]
            source_blocks[f"{middle}p1"] = [[0], [1]]
            sink_blocks[f"{middle}s0"] = [[1]]
        else:
            dims[0] = 1
            uppers.append(module(algebra, dims, {f"{middle}p1": [[1]]}))
            source_blocks[f"{middle}p0"] = [[1]]
            sink_blocks[f"{middle}s0"] = [[1, 0]]
            sink_blocks[f"{middle}s1"] = [[0, 1]]
    lowers.append(module(algebra, [1, 2, 1, 2, 1, 0], source_blocks))
    uppers.append(module(algebra, [0, 1, 2, 1, 2, 1], sink_blocks))
    return lowers, uppers


def two_handle_witness(algebra):
    blocks = {
        "ap0": [[1, 0], [0, 3]], "ap1": [[1, 0], [0, 1]],
        "as0": [[1, 0]], "as1": [[0, 1]],
        "bp0": [[1, 0]], "bp1": [[0, 1]], "bs0": [[1]], "bs1": [[3]],
        "cp0": [[3, 0], [0, 2]], "cp1": [[3, 0], [0, 3]],
        "cs0": [[1, 0]], "cs1": [[0, 1]],
        "dp0": [[1, 0]], "dp1": [[0, 1]], "ds0": [[3]], "ds1": [[2]],
    }
    return module(algebra, [2, 2, 1, 2, 1, 1], blocks)


def main():
    algebra = polygon_algebra()
    original, revised = lower(algebra, True), lower(algebra, False)
    ordinary, skew = upper_tests(algebra)
    seven, eight = witnesses(algebra)
    marked_lowers, marked_uppers = marked_arrow_tests(algebra)
    two = module(algebra, [1, 0, 1, 0, 0, 0], {"bp0": [[1]], "bp1": [[1]]})
    separated = polygon_algebra(separate_handles=True)
    separated_lower = lower(separated, False)
    paths, two_skews = upper_tests(separated, separate_handles=True)
    nine = two_handle_witness(separated)

    def hom_to_sum(source, targets):
        return sum(source.hom_dimension_to(target) for target in targets)

    checks = {
        "original_cross": hom_to_sum(original, ordinary),
        "original_to_seven": original.hom_dimension_to(seven),
        "seven_to_original_upper": hom_to_sum(seven, ordinary),
        "revised_cross": hom_to_sum(revised, ordinary + skew),
        "revised_to_eight": revised.hom_dimension_to(eight),
        "eight_to_revised_upper": hom_to_sum(eight, ordinary + skew),
        "marked_cross": sum(hom_to_sum(lower, marked_uppers) for lower in marked_lowers),
        "marked_to_two": sum(lower.hom_dimension_to(two) for lower in marked_lowers),
        "two_to_marked_upper": hom_to_sum(two, marked_uppers),
        "separate_handles_cross": hom_to_sum(separated_lower, paths + two_skews),
        "separate_handles_to_nine": separated_lower.hom_dimension_to(nine),
        "nine_to_separate_handles_upper": hom_to_sum(nine, paths + two_skews),
    }
    assert all(value == 0 for value in checks.values())
    assert hom_to_sum(seven, skew) == 1
    record = {
        "field": "Q", "qpa_rust": version("qpa-rust"), "algebra_dimension": 30,
        "vertex_order": VERTICES, "witness_dimension_vectors": [
            seven.dimension_vector, eight.dimension_vector, two.dimension_vector
        ], "hom_dimensions": checks, "seven_to_extra_upper": 1,
        "separate_handles_algebra_dimension": 29,
        "separate_handles_witness_dimension_vector": nine.dimension_vector,
    }
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
