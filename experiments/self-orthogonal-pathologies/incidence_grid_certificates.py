"""Certify embeddings of the residual eleven-point orders and all extensions of the standard example."""

import argparse
import itertools
import json
from pathlib import Path
from collections import Counter


def elements(mask):
    while mask:
        first_bit = mask & -mask
        yield first_bit.bit_length() - 1
        mask ^= first_bit


def opposite(below):
    return tuple(sum(1 << x for x, lower in enumerate(below) if lower >> y & 1)
                 for y in range(len(below)))


def decode(code):
    size = ord(code[1]) - 63
    bits = "".join(format(ord(char) - 63, "06b") for char in code[2:])
    return tuple(sum((int(bits[i * size + j]) << i) for i in range(size))
                 for j in range(size))


def encode(below):
    size = len(below)
    bits = "".join(str((below[j] >> i) & 1) for i in range(size) for j in range(size))
    bits += "0" * (-len(bits) % 6)
    return "&" + chr(63 + size) + "".join(chr(63 + int(bits[i:i + 6], 2))
                                           for i in range(0, len(bits), 6))


def induced(below, mask):
    vertices = tuple(elements(mask))
    return tuple(sum(1 << j for j, y in enumerate(vertices) if below[x] >> y & 1)
                 for x in vertices)


def standard(below):
    if len(below) != 10:
        return False
    above = opposite(below)
    atoms = [i for i in range(10) if below[i].bit_count() == 1 and above[i].bit_count() == 4]
    coatoms = [i for i in range(10) if below[i].bit_count() == 4 and above[i].bit_count() == 1]
    if len(atoms) != 4 or len(coatoms) != 4:
        return False
    upper = sum(1 << i for i in coatoms)
    sets = {above[i] & upper for i in atoms}
    return (len(sets) == 4 and all(s.bit_count() == 3 for s in sets)
            and len({below[i] for i in atoms}) == len({above[i] for i in coatoms}) == 1)


def standard_extensions():
    below = (0, 1, 1, 1, 1, *(31 ^ (1 << i) for i in range(1, 5)), 511)
    assert standard(below)
    above = opposite(below)
    for lower in range(1024):
        if any(below[x] & ~lower for x in elements(lower)):
            continue
        for upper in range(1024):
            if upper & lower or any(above[x] & ~upper or lower & ~below[x] for x in elements(upper)):
                continue
            yield tuple(row | (1024 if upper >> i & 1 else 0) for i, row in enumerate(below)) + (lower,)


def grid(side_lengths):
    coordinates = list(itertools.product(*(range(n) for n in side_lengths)))
    return tuple(sum(1 << j for j, v in enumerate(coordinates)
                     if v != u and all(a <= b for a, b in zip(v, u))) for u in coordinates)


def embedding(below, target):
    above, target_above = opposite(below), opposite(target)
    size, target_size = len(below), len(target)
    choices = []
    for x in range(size):
        lower, upper = below[x].bit_count(), above[x].bit_count()
        choices.append(sum(1 << y for y in range(target_size)
                           if target[y].bit_count() >= lower and target_above[y].bit_count() >= upper
                           and target_size - target[y].bit_count() - target_above[y].bit_count()
                           >= size - lower - upper))

    def visit(remaining, available, image):
        if not remaining:
            return image
        x = min(elements(remaining), key=lambda i: available[i].bit_count())
        rest = remaining ^ (1 << x)
        for y in elements(available[x]):
            updated = available.copy()
            for i in elements(rest):
                if below[x] >> i & 1:
                    updated[i] &= target[y]
                elif above[x] >> i & 1:
                    updated[i] &= target_above[y]
                else:
                    updated[i] &= ~(target[y] | target_above[y] | 1 << y)
                if not updated[i]:
                    break
            else:
                image[x] = y
                result = visit(rest, updated, image)
                if result is not None:
                    return result
        return None

    result = visit((1 << size) - 1, choices, [None] * size)
    if result is not None:
        assert len(set(result)) == size
        assert all((below[x] >> y & 1) == (target[result[x]] >> result[y] & 1)
                   for x in range(size) for y in range(size))
    return result


def extra_maximum(below):
    # A new maximal vertex has precisely the old bottom and four atoms below it.
    size = len(below)
    for direction, order in enumerate((below, opposite(below))):
        above = opposite(order)
        for x in range(size):
            remaining = ((1 << size) - 1) ^ (1 << x)
            if (not above[x] and order[x].bit_count() == 5
                    and all(order[y].bit_count() <= 1 for y in elements(order[x]))
                    and standard(induced(order, remaining))):
                return {"opposite": bool(direction), "vertex": x}
    return None


# genposetg 2.9.3 strict-closure labels. Each list gives a separating family
# of order filters whose inclusion order has finite subspace type.
FILTERS = {
    "&J???A?C?G?O?}@QASFON~?": [2, 17, 181, 297, 429, 511, 535, 607],
    "&J???A?C?G?O?}@QASEWN~?": [2, 49, 95, 297, 429, 563, 695],
    "&J?A?C?G?]?w@cAWF?N}O??": [1097, 1164, 1166, 1247, 1283, 1335, 1387, 1791],
    "&J?A?C?G?]?q@SAWEON}O??": [1047, 1098, 1164, 1387, 1421, 1453, 1791],
}


def verify_filters(below, filters):
    size = len(below)
    assert all(all(not (below[x] & f) or (f >> x & 1) for x in range(size)) for f in filters)
    for i in range(size):
        for j in range(size):
            if i != j and not (below[j] >> i & 1):
                assert any((f >> i & 1) and not (f >> j & 1) for f in filters)
    assert not list(critical_subsets(filters))


def bounded_four_coatoms(below):
    above = opposite(below)
    least = [i for i, row in enumerate(below) if not row]
    greatest = [i for i, row in enumerate(above) if not row]
    if len(least) != 1 or len(greatest) != 1 or least == greatest:
        return False
    full = (1 << len(below)) - 1
    inside = full ^ (1 << least[0]) ^ (1 << greatest[0])
    atoms = {i for i in elements(inside) if not below[i] & inside}
    coatoms = {i for i in elements(inside) if not above[i] & inside}
    if len(atoms | coatoms) != len(below) - 2 or min(len(atoms - coatoms), len(coatoms - atoms)) > 4:
        return False
    for four in itertools.combinations(atoms - coatoms, 4):
        mask = sum(1 << i for i in four)
        missing = {mask & ~below[j] for j in coatoms - atoms}
        if all(1 << i in missing for i in four):
            return False
    return True


def critical_subsets(filters):
    for size in (4, 6, 7, 8):
        for group in itertools.combinations(filters, size):
            neighbors = {f: {g for g in group if g != f and (not f & ~g or not g & ~f)}
                         for f in group}
            remaining = set(group)
            chains, forks = [], 0
            while remaining:
                component = {next(iter(remaining))}
                while (larger := component.union(*(neighbors[x] for x in component))) != component:
                    component = larger
                remaining -= component
                degrees = sorted(len(neighbors[x]) for x in component)
                if degrees == [len(component) - 1] * len(component):
                    chains.append(len(component))
                elif degrees == [1, 1, 2, 2]:
                    forks += 1
                else:
                    break
            else:
                if (not forks and sorted(chains) in ([1, 1, 1, 1], [2, 2, 2], [1, 3, 3], [1, 2, 5])
                        or forks == 1 and chains == [4]):
                    yield group


def separating_filters(below):
    import z3

    size = len(below)
    all_points = (1 << size) - 1
    masks = [f for f in range(1, all_points)
             if all(not (below[x] & f) for x in elements(all_points ^ f))]
    use = {f: z3.Bool(f"filter{f}") for f in masks}
    solver = z3.Solver()
    for i in range(size):
        for j in range(size):
            if i != j and not (below[j] >> i & 1):
                solver.add(z3.Or([use[f] for f in masks if f >> i & 1 and not f >> j & 1]))
    solver.add(z3.PbLe([(var, 1) for var in use.values()], 10))
    while solver.check() == z3.sat:
        model = solver.model()
        selected = [f for f in masks if z3.is_true(model[use[f]])]
        forbidden = list(critical_subsets(selected))
        if not forbidden:
            return selected
        for group in forbidden:
            solver.add(z3.Or([z3.Not(use[f]) for f in group]))
    raise ValueError("No separating-filter certificate within the ten-filter bound")


def oriented_path(directions):
    length = len(directions) + 1
    below = [0] * length
    for i, forward in enumerate(directions):
        if forward:
            below[i + 1] |= 1 << i
        else:
            below[i] |= 1 << (i + 1)
    for i in range(length):
        for j in range(length):
            if below[j] >> i & 1:
                below[j] |= below[i]
    return tuple(below)


def path_product(orientations):
    orders = [oriented_path(direction) for direction in orientations]
    points = list(itertools.product(*(range(len(order)) for order in orders)))
    return tuple(sum(1 << j for j, y in enumerate(points)
                     if x != y and all(a == b or order[a] >> b & 1
                                       for order, a, b in zip(orders, x, y))) for x in points)


def connected(order):
    above = opposite(order)
    reached = 1
    while True:
        enlarged = reached
        for i in elements(reached):
            enlarged |= order[i] | above[i]
        if enlarged == reached:
            return reached == (1 << len(order)) - 1
        reached = enlarged


def marked_extensions(order, core_size, new_count, comparison_budget):
    if not new_count:
        if connected(order):
            yield order
        return
    above = opposite(order)
    ideals = [m for m in range(1 << len(order)) if m.bit_count() <= comparison_budget
              and all(not order[i] & ~m for i in elements(m))]
    filters = [m for m in range(1 << core_size) if m.bit_count() <= comparison_budget
               and all(not above[i] & ~m for i in elements(m))]
    for lower in ideals:
        for upper in filters:
            cost = lower.bit_count() + upper.bit_count()
            if (cost > comparison_budget or lower & upper
                    or any(lower & ~order[i] for i in elements(upper))):
                continue
            point = 1 << len(order)
            extension = tuple(row | (point if upper >> i & 1 else 0)
                              for i, row in enumerate(order)) + (lower,)
            yield from marked_extensions(extension, core_size, new_count - 1, comparison_budget - cost)


def grids_for_sparse_orders(codes):
    paths = [(1, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
    remaining = {code: decode(code) for code in codes}
    result = {}
    for a, b in itertools.combinations_with_replacement(paths, 2):
        orientations = [(1,), (1,), a, b]
        target = path_product(orientations)
        for code, order in list(remaining.items()):
            image = embedding(order, target)
            if image is not None:
                result[code] = {"orientations": orientations, "image": image}
                del remaining[code]
        if not remaining:
            break
    assert not remaining
    return result


def sparse_certificates(options):
    existing = {}
    if options.replay:
        existing = json.loads(options.replay.read_text())["eleven_points"]
    eleven = {}
    for code in options.residual_orders.read_text().splitlines():
        below = decode(code)
        cost = len(below) + sum(row.bit_count() for row in below)
        if cost > 42:
            continue
        if bounded_four_coatoms(below):
            entry = {"four_coatoms": True}
        else:
            filters = existing[code]["filters"] if code in existing else separating_filters(below)
            verify_filters(below, filters)
            entry = {"filters": filters}
        eleven[code] = {"intervals": cost, **entry}
    assert Counter(e["intervals"] for e in eleven.values()) == {40: 4, 41: 46, 42: 90}
    histogram, at_44 = Counter(), []
    with options.twelve.open() as source:
        for line in source:
            code = line.strip()
            # The C++ stream emits strict transitive closures. Each one bit
            # is a strict interval and the final base-64 digit is zero padded.
            assert code[:2] == "&K" and len(code) == 26
            intervals = 12 + sum((ord(c) - 63).bit_count() for c in code[2:])
            histogram[intervals] += 1
            if intervals == 44:
                at_44.append(code)
    assert sum(histogram.values()) == 302205 and min(histogram) == 44 and histogram[44] == 106
    standard_order = (0, 1, 1, 1, 1, *(31 ^ (1 << i) for i in range(1, 5)), 511)
    containing_standard = {encode(ext) for ext in marked_extensions(standard_order, 10, 2, 3)}
    sparse = []
    for n in (13, 14, 15, 16):
        for h in (2, 3, 4, 5):
            data = json.loads((options.marked_directory / f"cert-{n}-45-{h}.json").read_text())
            assert (data["points"], data["interval_budget"], data["crown_half_size"]) == (n, 45, h)
            assert not set(data["counters"]) - {"disconnected", "twins", "projective_reinsertion"}
            sparse.append(data)
    return {"eleven_points": eleven, "twelve_point_residual_histogram": dict(histogram),
            "twelve_point_orders_at_44": grids_for_sparse_orders(at_44),
            "connected_extensions_of_standard_through_44": grids_for_sparse_orders(containing_standard),
            "marked_orders_through_45": sparse}



def cut_components(adjacency, allowed):
    """Connected components of an induced graph, as vertex masks."""
    while allowed:
        component = allowed & -allowed
        while True:
            larger = component
            for vertex in elements(component):
                larger |= adjacency[vertex] & allowed
            if larger == component:
                break
            component = larger
        allowed ^= component
        yield component


def hereditary_cut_block(below):
    """Certify unique paths and compute the defect covectors of Euclidean components."""
    from fractions import Fraction

    size = len(below)
    above = opposite(below)
    adjacency = [0] * size
    arrows = []
    for vertex in range(size):
        covers = [i for i in elements(below[vertex]) if not above[i] & below[vertex]]
        assert all(not below[i] & below[j] for i, j in itertools.combinations(covers, 2))
        for source in covers:
            adjacency[vertex] |= 1 << source
            adjacency[source] |= 1 << vertex
            arrows.append((source, vertex))

    defects = {}
    for component in cut_components(adjacency, (1 << size) - 1):
        order = list(elements(component))
        count = len(order)
        matrix = [[Fraction(2 if i == j else -((adjacency[i] >> j) & 1))
                   for j in order] for i in order]
        for col in range(count):
            pivot = matrix[col][col]
            if pivot == 0:
                assert col == count - 1
                break
            assert pivot > 0
            for row in range(col + 1, count):
                multiplier = matrix[row][col] / pivot
                for j in range(col + 1, count):
                    matrix[row][j] -= multiplier * matrix[col][j]
        if matrix[-1][-1] == 0:
            root = [Fraction(0)] * count
            root[-1] = 1
            for i in reversed(range(count - 1)):
                root[i] = -sum(matrix[i][j] * root[j] for j in range(i + 1, count)) / matrix[i][i]
            assert min(root) > 0
            delta = dict(zip(order, root))
            defect = [delta.get(i, 0) for i in range(size)]
            for source, target in arrows:
                if source in delta:
                    defect[target] -= delta[source]
            defects[component] = defect
    return adjacency, defects


def verify_regular_cut(below, entry):
    lower = entry["lower"]
    assert sorted(set(lower)) == lower and lower and len(lower) < len(below)
    lower_mask = sum(1 << x for x in lower)
    upper = list(elements(((1 << len(below)) - 1) ^ lower_mask))
    assert all(not below[v] & ~lower_mask for v in lower)
    left, h = hereditary_cut_block(induced(below, lower_mask))
    right, j = hereditary_cut_block(induced(below, ((1 << len(below)) - 1) ^ lower_mask))
    tests = {(lower.index(i), upper.index(v)) for i, v in entry["tests"]}
    above = opposite(below)

    def regular(rows, indices, component, adjacency, defect):
        mask = sum(1 << t for t, v in enumerate(indices) if rows >> v & 1) & component
        return all(sum(defect[i] for i in elements(part)) == 0
                   for part in cut_components(adjacency, mask))

    for a, b in itertools.product(h, j):
        assert any(a >> i & 1 and b >> v & 1
                   and regular(below[upper[v]], lower, a, left, h[a])
                   and regular(above[lower[i]], upper, b, right, j[b])
                   for i, v in tests)


def verify_interval_frontier(eleven_path, twelve_path, certificate):
    """Verify the finite certificate, including completeness within both supplied census streams."""
    from hashlib import sha256

    assert sha256(eleven_path.read_bytes()).hexdigest() == certificate["eleven_stream_sha256"]
    assert sha256(twelve_path.read_bytes()).hexdigest() == certificate["twelve_stream_sha256"]
    cap = certificate["interval_ceiling"]
    assert cap == 46
    twelve = set()
    with twelve_path.open() as file:
        for line in file:
            code = line.strip()
            if 12 + sum((ord(ch) - 63).bit_count() for ch in code[2:]) <= cap:
                twelve.add(code)
    assert len(twelve) == 2114
    standard_order = (0, 1, 1, 1, 1, *(31 ^ (1 << i) for i in range(1, 5)), 511)
    standard_cases = {encode(order)
                      for extra in (2, 3)
                      for order in marked_extensions(standard_order, 10, extra, cap - 39 - extra)}
    assert len(standard_cases) == 1095
    remaining_cores = [decode(c) for c in eleven_path.read_text().splitlines()
                       if 11 + sum((ord(ch) - 63).bit_count() for ch in c[2:]) == 43]
    assert len(remaining_cores) == 134
    eleven_cases = {encode(order) for core in remaining_cores
                    for order in marked_extensions(core, 11, 1, 2)
                    if len(order) + sum(row.bit_count() for row in order) == cap}
    assert len(eleven_cases) == 1374
    cases = certificate["orders"]
    assert set(cases) == twelve | standard_cases | eleven_cases
    orientations = [(1, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
    targets = {}
    for code, witness in cases.items():
        order = decode(code)
        if "lower" in witness:
            verify_regular_cut(order, witness)
        elif "core_filters" in witness:
            assert code in eleven_cases and code not in twelve and code not in standard_cases
            verify_filters(induced(order, (1 << 11) - 1), witness["core_filters"])
        else:
            key = tuple(witness["paths"])
            if key not in targets:
                targets[key] = path_product([(1,), (1,), *(orientations[i] for i in key)])
            target = targets[key]
            image = witness["image"]
            assert len(image) == len(order) and len(set(image)) == len(image)
            assert all(0 <= t < len(target) for t in image)
            assert all(((order[y] >> x) & 1) == ((target[image[y]] >> image[x]) & 1)
                       for x, y in itertools.product(range(len(order)), repeat=2))
    expected = {(n, h) for n in range(13, 18) for h in range(2, 6)
                if n >= 2*h + 2 and 8*h + 3 + n-2*h-2 + (3*(n-2*h-2)+2)//2 <= cap}
    found = {(c["points"], c["crown_half_size"]) for c in certificate["marked_counts"]}
    assert expected == found
    for counts in certificate["marked_counts"]:
        assert counts["interval_budget"] == cap
        assert set(counts["counters"]) <= {"disconnected", "chordal_intervals", "twins",
                                          "projective_reinsertion", "low_degree", "four_coatoms"}
    return len(cases)


def check_image(order, target, image):
    assert len(image) == len(order) and len(set(image)) == len(image)
    assert all(0 <= vertex < len(target) for vertex in image)
    assert all(((order[y] >> x) & 1) == ((target[image[y]] >> image[x]) & 1)
               for y in range(len(order)) for x in range(len(order)))


def apply_exchange(order, kind, mask):
    if kind.startswith("op"):
        return opposite(apply_exchange(opposite(order), kind[2:], mask))
    size = len(order)
    full = (1 << size) - 1
    complement = full ^ mask
    assert mask and complement and not (mask & ~full)
    assert all(not (order[v] & ~mask) for v in elements(mask))
    above = opposite(order)
    result = [row & (mask if mask >> i & 1 else complement)
              for i, row in enumerate(order)]
    if kind == "sum":
        for i in elements(mask):
            assert above[i] & complement == complement
            result[i] |= complement
    else:
        assert kind == "flip"
        least = {}
        for i in elements(mask):
            upper = above[i] & complement
            choices = [x for x in elements(upper) if not (order[x] & upper)]
            assert len(choices) == 1
            least[i] = choices[0]
            result[i] |= (order[least[i]] | (1 << least[i])) & complement
        for j in elements(mask):
            for i in elements(order[j]):
                assert least[i] == least[j] or order[least[j]] >> least[i] & 1
    return tuple(result)


def path_directions(order):
    size = len(order)
    stay = tuple(int(order[i + 1] >> i & 1) for i in range(size - 1))
    assert tuple(order) == path_product([stay])
    return stay


def block_certificate(order, certificate):
    """Return whether a certificate proves finite representation type."""
    kind, *values = certificate
    if kind == "flips":
        changes, proof = values
        for name, mask in changes:
            order = apply_exchange(order, name, mask)
        return block_certificate(order, proof)
    if kind in {"dynkin", "hereditary"}:
        _, affine = hereditary_cut_block(order)
        if kind == "dynkin":
            assert not affine
        return not affine
    if kind == "E8":
        index, image = values
        paths = [(1, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
        check_image(order, path_product([(1,), paths[index]]), image)
        return True
    assert kind == "rect"
    shape, paths, image = values
    assert tuple(shape) in {(2, 5), (3, 3), (2, 2, 2)}
    assert list(map(len, paths)) == shape
    check_image(order, path_product(list(map(path_directions, paths))), image)
    return False


def verify_finite_cut(order, certificate):
    lower, left, right = certificate
    mask = sum(1 << x for x in lower)
    full = (1 << len(order)) - 1
    assert lower == list(elements(mask)) and mask and mask < full
    assert all(not (order[x] & ~mask) for x in lower)
    finite = []
    for side, cut in ((mask, left), (full ^ mask, right)):
        suborder = induced(order, side)
        adjacency = [x | y for x, y in zip(suborder, opposite(suborder))]
        actual = sorted(tuple(elements(m)) for m in cut_components(
            adjacency, (1 << len(suborder)) - 1))
        assert actual == sorted(tuple(part) for part, _ in cut)
        blocks = [block_certificate(induced(suborder, sum(1 << x for x in part)), proof)
                  for part, proof in cut]
        finite.append(all(blocks))
    assert any(finite)


def verify_next_ceiling(eleven_path, twelve_path, certificate, large_path):
    """Check one ceiling beyond the previous verified lower bound."""
    from hashlib import sha256

    cap = certificate["interval_ceiling"]
    assert cap in (47, 48)
    for n, file in ((11, eleven_path), (12, twelve_path)):
        assert sha256(file.read_bytes()).hexdigest() == certificate["census_sha256"][str(n)]

    def interval_count(code):
        return ord(code[1]) - 63 + sum((ord(c) - 63).bit_count() for c in code[2:])

    std = (0, 1, 1, 1, 1, *(31 ^ (1 << i) for i in range(1, 5)), 511)
    streams = {10: [encode(std)], 11: eleven_path.read_text().splitlines(),
               12: twelve_path.read_text().splitlines()}
    minimal = {code for code in streams[12] if interval_count(code) == cap}
    large = set(certificate["large_residuals"])
    if cap == 48:
        assert large_path and set(large_path.read_text().splitlines()) == large and len(large) == 546
    assert all(len(decode(code)) >= 13 and interval_count(code) == cap for code in large)
    expected = minimal | large
    extensions = {}
    for n, floor in ((10, 39), (11, 43), (12, 44)):
        for code in streams[n]:
            cost = interval_count(code)
            if not floor <= cost <= cap - 3:
                continue
            for extra in range(max(1, 12 - n), 1 + (cap - cost) // 2):
                for order in marked_extensions(decode(code), n, extra, cap - cost - extra):
                    if len(order) + sum(r.bit_count() for r in order) != cap:
                        continue
                    above = opposite(order)
                    if any((order[i] | above[i]).bit_count() == 1 for i in range(n, len(order))):
                        continue
                    label = encode(order)
                    expected.add(label)
                    extensions[label] = n
    cases = certificate["orders"]
    assert set(cases) == expected
    paths = [(1, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
    grids = {}
    for code, evidence in cases.items():
        order = decode(code)
        if "lower" in evidence:
            verify_regular_cut(order, evidence)
        elif "finite_cut" in evidence:
            verify_finite_cut(order, evidence["finite_cut"])
        elif "core_filters" in evidence:
            assert extensions[code] == 11 and code not in minimal | large
            verify_filters(induced(order, (1 << 11) - 1), evidence["core_filters"])
        elif "free_endpoint" in evidence:
            vertex = evidence["free_endpoint"]
            assert len(order) == 12
            direction = order if not order[vertex] else opposite(order)
            assert not direction[vertex]
            above = opposite(direction)
            covers = [x for x in elements(above[vertex]) if not (direction[x] & above[vertex])]
            assert all(not (above[x] & above[y]) for x, y in itertools.combinations(covers, 2))
        elif "exchanges" in evidence:
            for kind, mask in evidence["exchanges"]:
                order = apply_exchange(order, kind, mask)
            grid = evidence["grid"]
            pair = tuple(grid["paths"])
            if pair not in grids:
                grids[pair] = path_product([(1,), (1,), *(paths[i] for i in pair)])
            check_image(order, grids[pair], grid["image"])
        elif "paths" in evidence:
            pair = tuple(evidence["paths"])
            if pair not in grids:
                grids[pair] = path_product([(1,), (1,), *(paths[i] for i in pair)])
            check_image(order, grids[pair], evidence["image"])
        else:
            raise ValueError("Unknown certificate for " + code)

    range_required = {(n, h) for n in range(13, 18) for h in range(2, 6)
                      if n >= 2*h + 2 and 8*h + 3 + n-2*h-2 + (3*(n-2*h-2)+2)//2 <= cap}
    marked = certificate["marked_counts"]
    assert {(x["points"], x["crown_half_size"]) for x in marked} == range_required
    for entry in marked:
        assert entry["interval_budget"] == cap
        allowed = {"disconnected", "chordal_intervals", "twins", "projective_reinsertion",
                   "low_degree", "four_coatoms", "euclidean_cycle_middle", "dynkin_after_two_layers"}
        if large:
            allowed.update({"unclassified", f"unclassified_at_{cap}"})
        assert set(entry["counters"]) <= allowed
    return len(cases)


def sharp_four_star_orders():
    # Vertices 0 and 1 are lower sources, 2--5 lower leaves, 6--9 upper
    # leaves, and 10 is the upper center. Include all transitive comparisons.
    lower_neighbors = [
        [[2, 3, 4, 5], [2, 3, 4], [2, 5], [3, 5]],
        [[2, 3, 4], [2, 3, 5], [2, 4, 5], [3, 4]],
    ]
    for subsets in lower_neighbors:
        below = [0, 0] + [1] * 4
        for arm, subset in enumerate(subsets):
            below.append(1 | (2 if arm else 0) | sum(1 << i for i in subset))
        below.append((1 << 10) - 1)
        yield tuple(below)


def build_oversized_43(options):
    entries = {}
    models = list(sharp_four_star_orders())
    for code in options.residual_orders.read_text().splitlines():
        below = decode(code)
        if len(below) + sum(row.bit_count() for row in below) != 43:
            continue
        if bounded_four_coatoms(below):
            entries[code] = {"four_coatoms": True}
            continue
        deletion = next((i for i in range(11) if standard(induced(below, 2047 ^ (1 << i)))), None)
        if deletion is not None:
            entries[code] = {"standard_deletion": deletion}
            continue
        for index, model in enumerate(models):
            for reverse in (False, True):
                image = embedding(below, opposite(model) if reverse else model)
                if image is not None:
                    entries[code] = {"four_star_model": index, "opposite": reverse, "image": image}
                    break
            if code in entries:
                break
        if code not in entries:
            entries[code] = {"filters": separating_filters(below)}
    options.output.write_text(json.dumps({"eleven_point_orders": entries}, indent=2) + "\n")


def verify_oversized_43(options):
    certificate = json.loads(options.output.read_text())
    entries = certificate["eleven_point_orders"]
    codes = options.residual_orders.read_text().splitlines()
    assert len(set(codes)) == len(codes) == 1688
    at_cost = {code for code in codes if sum(row.bit_count() for row in decode(code)) == 32}
    assert len(at_cost) == 134 and at_cost == set(entries)
    kinds = Counter()
    for code, evidence in entries.items():
        below = decode(code)
        if "filters" in evidence:
            verify_filters(below, evidence["filters"])
            kinds["filters"] += 1
        elif evidence.get("four_coatoms"):
            assert bounded_four_coatoms(below)
            kinds["four_coatoms"] += 1
        elif evidence.get("standard_deletion") is not None:
            assert standard(induced(below, 2047 ^ (1 << evidence["standard_deletion"])))
            kinds["standard"] += 1
        else:
            model = list(sharp_four_star_orders())[evidence["four_star_model"]]
            if evidence["opposite"]:
                model = opposite(model)
            check_image(below, model, evidence["image"])
            kinds["four_stars"] += 1
    assert kinds == {"filters":112, "four_coatoms":16, "standard":2, "four_stars":4}
    extensions = Counter()
    for order in standard_extensions():
        lower, upper = order[10], opposite(order)[10]
        if lower.bit_count() + upper.bit_count() != 3:
            continue
        # Turn the dual relative positions around the standard order.
        if lower.bit_count() > upper.bit_count():
            lower, upper = tuple(
                sum(1 << (9-i) for i in elements(mask)) for mask in (upper, lower)
            )
        assert upper & (1 << 9) and not (upper & 31)
        if lower == 0:
            assert upper.bit_count() == 3
            extensions["new_source_or_sink"] += 1
        else:
            assert lower == 1 and upper.bit_count() == 2
            extensions["new_chain"] += 1
    assert extensions == {"new_source_or_sink":12, "new_chain":8}
    print(f"verified {len(entries)} residual orders and {sum(extensions.values())} labelled standard-order extensions")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("residual_orders", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--twelve", type=Path, help="Twelve-point residual stream for the sparse certificate")
    parser.add_argument("--marked-directory", type=Path, help="Marked-crown counts at ceiling 45")
    parser.add_argument("--replay", type=Path, help="Reuse and verify existing sparse filter certificates")
    parser.add_argument("--verify-intervals", action="store_true",
                        help="Verify order embeddings and cuts in the interval certificate")
    parser.add_argument("--large-residuals", type=Path,
                        help="Canonical marked-crown orders on at least thirteen points at ceiling 48")
    parser.add_argument("--verify-oversized-43", action="store_true", help="Verify sharp summand conditions at 43 intervals")
    parser.add_argument("--build-oversized-43", action="store_true", help="Construct the 43-interval certificates from the full eleven-point stream")
    options = parser.parse_args()
    if options.build_oversized_43:
        build_oversized_43(options)
        verify_oversized_43(options)
        return
    if options.verify_oversized_43:
        verify_oversized_43(options)
        return
    if options.verify_intervals:
        if not options.twelve:
            parser.error("--twelve is needed for the interval certificate")
        certificate = json.loads(options.output.read_text())
        if certificate["interval_ceiling"] == 46:
            count = verify_interval_frontier(options.residual_orders, options.twelve, certificate)
        else:
            count = verify_next_ceiling(options.residual_orders, options.twelve, certificate,
                                        options.large_residuals)
        print(f"Verified {count} incidence certificates")
        return
    if options.twelve:
        if not options.marked_directory:
            parser.error("--twelve requires --marked-directory")
        result = sparse_certificates(options)
        options.output.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
        return
    target = grid((2, 2, 4, 4))
    def certify(order):
        image = embedding(order, target)
        if image is not None:
            return {"grid": image}
        fork = extra_maximum(order)
        assert fork is not None
        return {"standard_with_extra_extremum": fork}

    residual, filters = {}, {}
    for line in options.residual_orders.read_text().splitlines():
        order = decode(line)
        assert encode(order) == line
        if len(order) + sum(row.bit_count() for row in order) <= 40:
            verify_filters(order, FILTERS[line])
            filters[line] = FILTERS[line]
        residual[line] = certify(order)
    assert set(filters) == set(FILTERS) and len(residual) == 1688
    extensions = {encode(order): certify(order) for order in standard_extensions()}
    assert len(extensions) == 192
    data = {"grid_side_lengths": [2, 2, 4, 4], "residual_orders": residual,
            "extensions_of_the_standard_example": extensions, "separating_filters": filters}
    options.output.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
