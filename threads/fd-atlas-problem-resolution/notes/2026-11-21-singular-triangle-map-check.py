"""Exhaust the c-map reduction over F_2 for dim W <= 4 and dim V <= 3.

Columns and vectors are bit masks. Orbit search uses invertible elementary
Jordan-module maps only. No algebra classification is assumed in the search.
"""
from collections import deque
from itertools import product


def partitions(bound, max_part):
    def extend(parts, remaining, largest):
        yield parts
        for length in range(1, min(largest, remaining) + 1):
            yield from extend(parts + (length,), remaining - length, length)
    return list(extend((), bound, max_part))


def starts(parts):
    return [sum(parts[:i]) for i in range(len(parts))]


def evaluate(columns, vector):
    result = 0
    for i, col in enumerate(columns):
        if vector & (1 << i):
            result ^= col
    return result


def shift(parts, vector):
    last = sum(1 << (i + length - 1) for i, length in zip(starts(parts), parts))
    return (vector & ~last) << 1


def expand(parts, target, images):
    columns = []
    for length, image in zip(parts, images):
        for _ in range(length):
            columns.append(image)
            image = shift(target, image)
    return tuple(columns)


def candidates(w, v):
    choices = []
    for length in w:
        choices.append([z for z in range(1 << sum(v))
                        if expand((length + 1,), v, (z,))[-1] == 0])
    heads = sum(1 << i for i in starts(v))
    long = sum(1 << i for i, size in enumerate(w) if size == 3)
    for images in product(*choices):
        if any(evaluate(images, u) & heads == 0
               for u in range(1 << len(w)) if u & long):
            continue
        yield expand(w, v, images)


def elementary(parts):
    offsets = starts(parts)
    identity = [1 << i for i in range(sum(parts))]
    for i, src in enumerate(parts):
        for j, dst in enumerate(parts):
            for degree in range(max(0, dst - src), dst):
                if i == j and degree == 0:
                    continue
                matrix = identity.copy()
                for power in range(min(src, dst - degree)):
                    matrix[offsets[i] + power] ^= 1 << (offsets[j] + degree + power)
                yield tuple(matrix)


# Source lengths, target lengths, images of each source generator.
blocks = [((i,), (j,), (1,)) for i in (1, 2, 3) for j in (1, 2) if j <= i]
blocks += [((1,), (2,), (2,)), ((2,), (2,), (2,)), ((3, 1), (2,), (1, 2))]
blocks += [((i,), (), (0,)) for i in (1, 2)] + [((), (i,), ()) for i in (1, 2)]


def normal_forms(w, v):
    def extend(rem_w, rem_v, images, first):
        if not rem_w and not rem_v:
            yield expand(w, v, images)
            return
        for idx in range(first, len(blocks)):
            ws, vs, zs = blocks[idx]
            left = rem_w.copy()
            right = rem_v.copy()
            new = images.copy()
            try:
                source = []
                for length in ws:
                    pos = next(i for i in left if w[i] == length)
                    left.remove(pos)
                    source.append(pos)
                offset = 0
                if vs:
                    pos = next(j for j in right if v[j] == vs[0])
                    right.remove(pos)
                    offset = starts(v)[pos]
            except StopIteration:
                continue
            for i, z in zip(source, zs):
                new[i] = z << offset
            yield from extend(left, right, new, idx)
    yield from extend(list(range(len(w))), list(range(len(v))), [0] * len(w), 0)


def main():
    pairs = maps = orbits = 0
    for w in partitions(4, 3):
        for v in partitions(3, 2):
            allowed = set(candidates(w, v))
            source_ops = list(elementary(w))
            target_ops = list(elementary(v))
            covered = set()
            for seed in normal_forms(w, v):
                if seed in covered:
                    raise AssertionError(('repeated orbit', w, v, seed))
                queue = deque([seed])
                covered.add(seed)
                while queue:
                    c = queue.popleft()
                    neighbors = [tuple(evaluate(c, col) for col in op) for op in source_ops]
                    neighbors += [tuple(evaluate(op, col) for col in c) for op in target_ops]
                    for new in neighbors:
                        if new not in covered:
                            covered.add(new)
                            queue.append(new)
                orbits += 1
            assert covered == allowed, (w, v, len(covered), len(allowed))
            maps += len(allowed)
            pairs += 1
    print(f'{pairs} Jordan-type pairs, {maps} admissible maps, {orbits} distinct normal forms')


if __name__ == '__main__':
    main()
