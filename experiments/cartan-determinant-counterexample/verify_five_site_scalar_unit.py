"""Replay the signed Cartan matrix and the physical Hochschild rows on five sites."""

from collections import Counter
from itertools import permutations, product
import argparse
import json

from sympy import Matrix, ones


SITES = range(5)
TYPES = range(4)  # positive colors 0,1, then negative colors 0,1
FAR_KERNEL = [(7, 2), (2, 2), (6, 7), (5, 2), (5, 6)]


def step(arrow):
    return 1 if arrow < 2 else -1


def legal(left, right):
    if step(left) == step(right):
        return left != right
    return step(left) == 1


def mask(word):
    return tuple(legal(left, right) for left, right in zip(word, word[1:]))


def endpoint(word):
    return sum(map(step, word)) % 5


def quartic(term):
    bonds = mask(term)
    return len(term) == 4 and bonds[1] and (bonds[0] or bonds[2])


def physical_rows(site):
    """Each tuple in a row names one independent flattened-word cocycle."""
    rows = {offset: [] for offset in SITES}
    for word in product(range(2), range(2), range(2, 4), range(2, 4)):
        if quartic(word):
            rows[0].append((word,))
    for base, reverse in ((0, 2), (2, 0)):
        direction = step(base)
        rows[-direction % 5].append(tuple(
            (base+i, base+1-i, base+i, base+i) for i in range(2)
        ))
        offset = 3 * direction % 5
        for i in range(2):
            rows[offset].append((
                (base+i,) * 3,
                (reverse+i, reverse+1-i, reverse+i, base+i),
            ))
    for offset, count in zip((2, 3), FAR_KERNEL[site]):
        used = {term for row in rows[offset] for term in row}
        candidates = (word for word in product(TYPES, repeat=4)
                      if endpoint(word) == offset and quartic(word) and word not in used)
        while len(rows[offset]) < count:
            rows[offset].append((next(candidates),))
    for offset, block in rows.items():
        terms = [term for row in block for term in row]
        assert len(set(terms)) == len(terms)
        assert all(endpoint(term) == offset for term in terms)
        assert all(quartic(term) or (len(term) == 3 and not any(mask(term))) for term in terms)
    return rows



def right_action_rows(site):
    """The five-arrow word specifies U, its right action, and the cochain on S."""
    pairs = []
    for a, b, d in product(range(2), repeat=3):
        pairs.append((a, 2+b, 3-b, d, 1-d))
    for a, d in product(range(2), repeat=2):
        pairs.append((a, 1-a, a, 2+d, 3-d))
    passive = {offset: [] for offset in SITES}
    for a, b in product(range(2), repeat=2):
        passive[0].append(((a, 1-a, 2+b, 2+b),))
    for base, reverse in ((0, 2), (2, 0)):
        direction = step(base)
        passive[-direction % 5].append(tuple(
            (base+i, base+1-i, base+i, base+i) for i in range(2)
        ))
        for i in range(2):
            passive[3*direction % 5].append((
                (base+i,) * 3,
                (base+i, reverse+i, reverse+1-i, reverse+i),
            ))
    far = [(6, 2), (10, 2), (11, 3), (10, 2), (8, 6)]
    for offset, target in zip((2, 3), far[site]):
        tops = {word[:4] for word in pairs if endpoint(word[:4]) == offset}
        used = tops | {term for row in passive[offset] for term in row}
        candidates = (word for word in product(TYPES, repeat=4)
                      if endpoint(word) == offset and quartic(word) and word not in used)
        while len(passive[offset]) + len(tops) < target:
            passive[offset].append((next(candidates),))
    counts = Counter({offset: len(block) for offset, block in passive.items()})
    for word in pairs:
        assert all(legal(word[i], word[i+1]) for i in (0, 1, 3))
        counts[endpoint(word[:4])] += 1
        counts[endpoint(word)] += 1
    for offset, block in passive.items():
        terms = [term for row in block for term in row]
        assert all(endpoint(term) == offset for term in terms)
        assert all(quartic(term) or (len(term) == 3 and not any(mask(term))) for term in terms)
        assert len(set(terms)) == len(terms)
        assert not {word[:4] for word in pairs}.intersection(terms)
    return counts, {'right_action_prefixes': pairs, 'passive_rows_by_offset': passive}


def primitive_sector_counts():
    """Count degree-three sectors of length six by walks and rotations."""
    counts = Counter()
    seen = set()
    for word in product(TYPES, repeat=6):
        if endpoint(word):
            continue
        for start in SITES:
            site = start
            arrows = []
            for arrow in word:
                arrows.append((site, arrow))
                site = (site + step(arrow)) % 5
            rotations = {tuple(arrows[i:] + arrows[:i]) for i in range(6)}
            key = min(rotations)
            if key in seen or len(rotations) < 6:
                continue
            seen.add(key)
            bonds = [legal(word[i], word[(i+1) % 6]) for i in range(6)]
            missing = [i for i, present in enumerate(bonds) if not present]
            if len(missing) == 1:
                counts['five consecutive legal bonds'] += 1
            elif len(missing) == 2 and missing[1]-missing[0] == 3:
                counts['two runs of two legal bonds'] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--right-actions', action='store_true')
    options = parser.parse_args()
    old_offsets = Counter({0: 1})
    for arrow in TYPES:
        old_offsets[endpoint((arrow,))] += 1
    for word in product(TYPES, repeat=2):
        if legal(*word):
            old_offsets[endpoint(word)] += 1
    old = Matrix(5, 5, lambda i, j: old_offsets[(j-i) % 5])
    if options.right_actions:
        counts, rows = zip(*(right_action_rows(site) for site in SITES))
        kernel = Matrix(5, 5, lambda i, j: counts[i][(j-i) % 5])
        scalar_column, scalar_row, dimension = 13, 13, 4231
    else:
        rows = [physical_rows(site) for site in SITES]
        kernel = Matrix(5, 5, lambda i, j: len(rows[i][(j-i) % 5]))
        scalar_column, scalar_row, dimension = 13, 12, 3977
    signed = old-kernel
    cofactors = [int(signed.cofactor(4, j)) for j in SITES]
    assert signed.det() == -1
    symmetries = [p for p in permutations(SITES)
                  if all(signed[p[i], p[j]] == signed[i, j] for i in SITES for j in SITES)]
    assert len(symmetries) == 1
    full = (signed + scalar_column*scalar_row*ones(5)).row_join(scalar_column*ones(5, 1))
    full = full.col_join((scalar_row*ones(1, 5)).row_join(ones(1)))
    assert full.det() == -1 and sum(full) == dimension
    counts = primitive_sector_counts()
    assert sorted(counts.values()) == [20, 80]
    print(json.dumps({
        'arrows': ['positive 0', 'positive 1', 'negative 0', 'negative 1'],
        'ordinary_base_cartan': old.tolist(),
        'kernel_dimensions': kernel.tolist(),
        'signed_matrix': signed.tolist(),
        'last_row_cofactors': cofactors,
        'cartan': full.tolist(),
        'ordinary_dimension': int(sum(full)),
        'determinant': int(full.det()),
        'number_of_signed_matrix_symmetries': len(symmetries),
        'degree_three_primitive_six_arrow_sectors': counts,
        'physical_rows_by_site': rows,
    }, default=int, indent=2))


if __name__ == '__main__':
    main()
