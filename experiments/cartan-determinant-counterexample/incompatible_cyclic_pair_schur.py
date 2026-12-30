"""Check the characteristic-independent integer bounds in incompatible-pairs.md."""
from collections import Counter
from itertools import product
import json

P, Q = 3, 12
ALL = range(1, 16)


def axes(mask):
    return [1 << i for i in range(4) if (1 << i) & mask]


def submasks(mask):
    return [n for n in ALL if n & mask == n]


def forced_span(coordinates, labels):
    # Each named line is the sum of two disjoint coordinate axes.
    # Adding a line after a coordinate in its pair forces the other coordinate.
    basis = set(axes(coordinates))
    for line, present in zip((P, Q), labels):
        if present:
            if any(i in basis for i in axes(line)):
                basis.update(axes(line))
            else:
                basis.add(line)
    return basis


def old_entries(e, b, h, s, f, k):
    # Row/column data with the unused T4 coordinate removed.
    u = 8 + e + s - 4 * h + 2 * sum(k)
    total = (e + s - 8 - 5 * u) // 2
    v = (total + k[0] - k[1]) // 2
    return ((4, 4 + b, 1 + f[0], 1 + f[1]),
            (u, 1, v, total - v), e+s-h)


def dot(a, b):
    return sum(i*j for i, j in zip(a, b))


def kappa_options(square_axes, s, line):
    h = square_axes.bit_count()
    if square_axes & line != line or s == h:
        return [0]
    if s == 1:
        return [1]
    return [0, 1]


def configurations(coordinate_y):
    for by in ALL:
        if any(by & line == line for line in (P, Q)):
            continue
        if not coordinate_y and by.bit_count() != 1:
            continue
        ey = by.bit_count() if coordinate_y else 2
        for hy in submasks(by):
            for sy in range(1, hy.bit_count()+1):
                row_y, col_y, soc_y = old_entries(
                    ey, by.bit_count(), hy.bit_count(), sy, (0, 0), (0, 0))
                for bx, f in product(ALL, ((1, 0), (0, 1), (1, 1))):
                    required_x = forced_span(bx, f)
                    forced_axes = {i for i in (1, 2, 4, 8) if i in required_x}
                    if forced_axes != set(axes(bx)):
                        continue
                    forced_labels = tuple(
                        int(l in required_x or set(axes(l)) <= required_x)
                        for l in (P, Q))
                    if f != forced_labels:
                        continue
                    if len(forced_span(bx | by, f)) > 3:
                        continue
                    for ex in range(len(required_x), 4):
                        if ex == 3 and by & bx != by:
                            continue
                        for hx in submasks(bx):
                            if not hx & hy:
                                continue
                            h = hx.bit_count()
                            for sx in range(1, h+1):
                                for k in product(kappa_options(hx, sx, P),
                                                 kappa_options(hx, sx, Q)):
                                    row_x, col_x, soc_x = old_entries(
                                        ex, bx.bit_count(), h, sx, f, k)
                                    # Incomparable ideals give no top maps.
                                    xy = soc_y + (bx & hy).bit_count()
                                    yx_ranks = [(by & hx).bit_count()] if coordinate_y else range(1, h+1)
                                    for d_yx in yx_ranks:
                                        a = 1 + ex + sx - dot(row_x, col_x)
                                        b = xy - dot(row_x, col_y)
                                        c = soc_x + d_yx - dot(row_y, col_x)
                                        d = 1 + ey + sy - dot(row_y, col_y)
                                        yield a*d-b*c


def main():
    out = {}
    for key, is_coordinate in [('coordinate', True), ('noncoordinate', False)]:
        counts = Counter(configurations(is_coordinate))
        out[key] = {
            'cases': sum(counts.values()),
            'minimum': min(counts),
            'maximum': max(counts),
            'zero': counts[0],
            'one': counts[1],
            'distribution': dict(sorted(counts.items())),
        }
    print(json.dumps(out, sort_keys=True))
    assert [(out[k]['cases'], out[k]['minimum'], out[k]['maximum'])
            for k in ('coordinate', 'noncoordinate')] == [(584, -17, 0), (320, -18, 0)]


if __name__ == '__main__':
    main()
