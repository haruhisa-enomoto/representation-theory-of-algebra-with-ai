"""Construct the finite bar diagonal sections for the odd-cycle windows over F2."""

import argparse
import hashlib
import json
from collections import Counter
from dataclasses import dataclass


# A word lists its arrows in traversal order. Matrix products act right to left.
type Word = tuple[int, ...]
type Polynomial = frozenset[Word]
type Cut = tuple[int, int]
type Simplex = tuple[Word, tuple[Cut, ...]]
ZERO: Polynomial = frozenset()
ONE: Polynomial = frozenset({()})
SLOTS = (0, 1, 1)  # root, first copy of the bulk, second copy of the bulk


def toggle(terms, item):
    if item in terms:
        terms.remove(item)
    else:
        terms.add(item)


def product(left, right):
    terms = set()
    for after in left:
        for before in right:
            toggle(terms, before + after)
    return frozenset(terms)


class Matrix(dict):
    """Sparse matrix of F2-linear combinations of paths."""

    def __add__(self, other):
        result = Matrix(self)
        for position, polynomial in other.items():
            value = result.get(position, ZERO) ^ polynomial
            if value:
                result[position] = value
            else:
                result.pop(position, None)
        return result

    def __matmul__(self, other):
        result = Matrix()
        for (i, j), left in self.items():
            for (k, l), right in other.items():
                if j == k:
                    result = result + Matrix({(i, l): product(left, right)})
        return result

    def block(self, rows, columns):
        return Matrix({(i, j): p for (i, j), p in self.items()
                       if i in rows and j in columns})


def diagonal(slots):
    return Matrix({(i, i): ONE for i in slots})


@dataclass(frozen=True)
class Cell:
    name: str
    start: int
    end: int
    degree: int
    weight: int
    differential: Polynomial


class Chart:
    def __init__(self):
        self.cells = []

    def add(self, name, start, end, degree, weight, differential=ZERO):
        index = len(self.cells)
        self.cells.append(Cell(name, start, end, degree, weight, differential))
        return frozenset({(index,)})

    def matrix(self, name, rows, columns, degree, weight, differential=None):
        differential = differential or Matrix()
        return Matrix({
            (i, j): self.add(f"{name}[{i},{j}]", SLOTS[j], SLOTS[i], degree,
                             weight, differential.get((i, j), ZERO))
            for i in rows for j in columns
        })

    def invert(self, name, forward, rows, columns, homotopy_weight, last_weight):
        reverse = self.matrix(name + "_inv", columns, rows, 0, 1)
        source_h = self.matrix(name + "_hs", columns, columns, -1, homotopy_weight,
                               reverse @ forward + diagonal(columns))
        target_h = self.matrix(name + "_ht", rows, rows, -1, homotopy_weight,
                               forward @ reverse + diagonal(rows))
        self.matrix(name + "_coh", rows, columns, -2, last_weight,
                    forward @ source_h + target_h @ forward)
        return reverse

    def polynomial_parameter(self, name):
        old = list(self.cells)
        loops = [self.add(f"{name}[{v}]", v, v, 0, 1) for v in (0, 1)]
        commuting = []
        for index, cell in enumerate(old):
            arrow = frozenset({(index,)})
            differential = product(loops[cell.end], arrow) ^ product(arrow, loops[cell.start])
            for word in cell.differential:
                for j, letter in enumerate(word):
                    mixed = word[:j] + (commuting[letter],) + word[j + 1:]
                    differential ^= {mixed}
            commuting.append(len(self.cells))
            self.add(f"{name}/{cell.name}", cell.start, cell.end, cell.degree - 1,
                     cell.weight + 1, differential)
        return Matrix({(0, 0): loops[0]})


def odd_cycle_chart(relative):
    chart = Chart()
    root, bulk, all_slots = (0,), (1, 2), (0, 1, 2)
    root_id = diagonal(root)
    time_block = chart.matrix("T", (0, 1), (0, 2), 0, 1)
    time_inverse = chart.invert("T", time_block, (0, 1), (0, 2), 2, 3)
    time = time_block + Matrix({(2, 1): ONE})
    time_inverse += Matrix({(1, 2): ONE})
    double_block = chart.matrix("D", bulk, bulk, 0, 1)
    double_inverse = chart.invert("D", double_block, bulk, bulk, 2, 3) + root_id
    double = double_block + root_id
    z = chart.matrix("z", (1,), root, 0, 1)
    w = chart.matrix("w", root, (1,), 0, 1)
    c = chart.matrix("c", root, root, 0, 1)

    def state(name, initial, left, right):
        interior = chart.matrix(name, bulk, bulk, 0, 1)
        translate = left @ (initial + interior) @ right
        survivor = translate.block(bulk, bulk)
        chart.matrix("q_" + name, bulk, bulk, -1, 8, interior + survivor)
        return translate + survivor

    forward_z = state("f_z", time @ z, time, time_inverse)
    forward_w = state("f_w", w @ time_inverse, time, time_inverse)
    backward_z = state("b_z", forward_z.block(all_slots, root), time_inverse, time)
    backward_w = state("b_w", forward_w.block(root, all_slots), time_inverse, time)
    a_plus = backward_z.block((2,), root)
    a_minus = backward_w.block(root, (2,))
    mixed_l = z + a_plus + double_inverse @ a_plus + time_inverse @ a_plus
    mixed_m = w + a_minus + a_minus @ double + a_minus @ time
    defect = diagonal(all_slots) + time_inverse @ double_inverse @ time @ time @ double
    chart.matrix("full", all_slots, all_slots, -1, 8, defect + mixed_l + mixed_m + c)
    k_plus = root_id + c + backward_z.block(root, root) + mixed_m @ double_inverse @ a_plus
    k_minus = root_id + backward_w.block(root, root)

    if relative:
        chart.matrix("kill_c", root, root, -1, 1, c)
    t_plus = chart.polynomial_parameter("t_plus")
    if relative:
        chart.matrix("e_plus", root, root, -1, 4, forward_z.block(root, root) + t_plus)
    t_minus = chart.polynomial_parameter("t_minus")
    if relative:
        chart.matrix("e_minus", root, root, -1, 4, forward_w.block(root, root) + t_minus)
    chart.invert("root_plus", k_plus + t_plus, root, root, 15, 32)
    chart.invert("root_minus", k_minus + t_minus, root, root, 15, 32)
    return chart.cells


def check_presentation(cells, window_height):
    for index, cell in enumerate(cells):
        second_differential = set()
        for word in cell.differential:
            at = cell.start
            degree = weight = 0
            for j, letter in enumerate(word):
                assert letter < index and cells[letter].start == at, cell.name
                at = cells[letter].end
                degree += cells[letter].degree
                weight += cells[letter].weight
                for replacement in cells[letter].differential:
                    toggle(second_differential, word[:j] + replacement + word[j + 1:])
            assert at == cell.end and degree == cell.degree + 1, cell.name
            assert weight <= cell.weight <= window_height, cell.name
        assert not second_differential, cell.name


def bar_differential(chain, cells):
    result = set()
    for word, cuts in chain:
        if len(cuts) > 1:
            for i in range(len(cuts)):
                toggle(result, (word, cuts[:i] + cuts[i + 1:]))
        for j, letter in enumerate(word):
            for replacement in cells[letter].differential:
                new_word = word[:j] + replacement + word[j + 1:]
                shift = len(replacement) - 1
                new_cuts = tuple((pos + shift if pos > j else pos, layer) for pos, layer in cuts)
                toggle(result, (new_word, new_cuts))
    return result


def prism(chain, cells):
    result = set()
    for word, cuts in chain:
        prefix = [0]
        for letter in word:
            prefix.append(prefix[-1] + cells[letter].weight)
        above = tuple((pos, max(layer, prefix[pos])) for pos, layer in cuts)
        # Prism from the constant cut to 'above'. Only its first summand survives.
        last_collapse = max((i for i in range(len(above) - 1)
                             if above[i] == above[i + 1]), default=-1)
        if last_collapse == -1 and above[0] != (0, 0):
            toggle(result, (word, ((0, 0),) + above))
        # Prism from the identity to 'above'.
        for i, cut in enumerate(cuts):
            if i > last_collapse and cut != above[i]:
                toggle(result, (word, cuts[:i + 1] + above[i:]))
    return result


def image_of_boundary(index, cells, images):
    word = (index,)
    rhs = {(word, ((0, 0),)), (word, ((1, 0),))}
    for term in cells[index].differential:
        for j, letter in enumerate(term):
            for middle, cuts in images[letter]:
                new_word = term[:j] + middle + term[j + 1:]
                new_cuts = tuple((pos + j, layer) for pos, layer in cuts)
                toggle(rhs, (new_word, new_cuts))
    return rhs


def check_image(index, image, cells, window_height):
    cell = cells[index]
    for word, cuts in image:
        at = cell.start
        prefix = [0]
        degree = 1 - len(cuts)
        for letter in word:
            assert cells[letter].start == at, cell.name
            at = cells[letter].end
            degree += cells[letter].degree
            prefix.append(prefix[-1] + cells[letter].weight)
        assert at == cell.end and degree == cell.degree - 1, cell.name
        assert prefix[-1] <= cell.weight and len(cuts) >= 2, cell.name
        assert all(0 <= pos <= len(word) and 0 <= layer <= window_height
                   for pos, layer in cuts), cell.name
        for (pos, layer), (after, upper) in zip(cuts, cuts[1:]):
            assert pos <= after and layer < upper, cell.name
            assert upper - layer >= prefix[after] - prefix[pos], cell.name


def encode_image(name, terms):
    return json.dumps([name, sorted(terms)], separators=(",", ":")) + "\n"


def construct(cells, window_height, export, common_index=None):
    check_presentation(cells, window_height)
    images = []
    counts = Counter()
    digest = hashlib.sha256()
    common_digest = hashlib.sha256()
    common_count = 0
    max_passes = 0
    for index, cell in enumerate(cells):
        rhs = image_of_boundary(index, cells, images)
        residual = rhs
        image = set()
        passes = 0
        while residual:
            assert passes <= -cell.degree, cell.name
            primitive = prism(residual, cells)
            residual = residual ^ bar_differential(primitive, cells)
            image ^= primitive
            passes += 1
        check_image(index, image, cells, window_height)
        assert bar_differential(image, cells) == rhs, cell.name
        images.append(image)
        max_passes = max(max_passes, passes)
        counts.update(len(cuts) - 1 for _, cuts in image)
        line = encode_image(cell.name, image)
        digest.update(line.encode())
        if export:
            export.write(line)
        if common_index is not None and index in common_index:
            assert common_index[index] == common_count
            translated = ((tuple(common_index[a] for a in word), cuts) for word, cuts in image)
            common_digest.update(encode_image(cell.name, translated).encode())
            common_count += 1
    result = {"generators": len(cells), "terms_by_bar_degree": dict(sorted(counts.items())),
              "largest_image": max(map(len, images)), "passes": max_passes,
              "sha256": digest.hexdigest()}
    if common_index is not None:
        assert common_count == len(common_index)
        result["restricted_R_sha256"] = common_digest.hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chart", choices=("R", "S"))
    parser.add_argument("--write-section", type=argparse.FileType("w"),
                        help="write one JSON record per generator (integer arrow indices)")
    parser.add_argument("--common-digest", action="store_true",
                        help="also hash the shared generators in R coordinates")
    options = parser.parse_args()
    cells = odd_cycle_chart(options.chart == "S")
    assert len(cells) == (350 if options.chart == "R" else 357)
    common_index = None
    if options.common_digest:
        by_name = {cell.name: i for i, cell in enumerate(odd_cycle_chart(False))}
        common_index = {i: by_name[cell.name] for i, cell in enumerate(cells)
                        if cell.name in by_name}
        assert len(common_index) == 350
    print(json.dumps(construct(cells, 32, options.write_section, common_index), sort_keys=True))


if __name__ == "__main__":
    main()
